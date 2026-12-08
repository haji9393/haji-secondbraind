.bail on
.mode csv
.import /Users/haji/Downloads/Payla/users.csv users
.import /Users/haji/Downloads/Payla/transactions.csv loans
.import /Users/haji/Downloads/Payla/comms_log.csv comms
.import /Users/haji/Downloads/Payla/campaign_costs.csv costs
.mode list
CREATE UNIQUE INDEX users_key ON users(client_id);
CREATE UNIQUE INDEX loans_key ON loans(loan_id);
CREATE UNIQUE INDEX costs_key ON costs(channel);
CREATE TEMP VIEW profiles AS
 SELECT *,MAX(signup_date,approved_date) AS ready,NULLIF(first_availment_date,'') AS marker
 FROM users WHERE approved_date<>'' AND signup_date<>'';
CREATE TEMP TABLE history AS SELECT l.client_id, l.loan_id, l.availed_ts AS t, p.ready
 FROM loans l LEFT JOIN profiles p USING(client_id) WHERE CAST(l.principal AS REAL)>0;
CREATE INDEX history_client_t ON history(client_id,t);
CREATE TEMP TABLE candidate_sends AS SELECT DISTINCT c.* FROM comms c JOIN users u USING(client_id);
CREATE TEMP TABLE verified AS
 SELECT client_id, channel, send_ts AS t, delivered, campaign_id
 FROM (SELECT *,COUNT(*) OVER(PARTITION BY send_id) AS copies FROM candidate_sends)
 JOIN costs USING(channel) WHERE copies=1;
CREATE INDEX verified_client_t ON verified(client_id,t);
SELECT 'sources', (SELECT COUNT(*) FROM users),(SELECT COUNT(*) FROM loans),(SELECT COUNT(*) FROM comms),(SELECT COUNT(*) FROM costs);
SELECT 'history and accepted sends',count(*),sum(ready IS NOT NULL AND t>=ready),(SELECT count(*) FROM verified)
 FROM history;
SELECT 'loan join', count(*),count(u.client_id),sum(l.client_id=''),COUNT(DISTINCT l.loan_id) FROM loans l LEFT JOIN users u USING(client_id);
SELECT 'send join',count(*),count(u.client_id),COUNT(DISTINCT send_id) FROM comms LEFT JOIN users u USING(client_id);
CREATE TEMP TABLE landmarks(label TEXT, at TEXT);
INSERT INTO landmarks VALUES ('Dec8','2026-12-08 16:00:00'),('Dec7','2026-12-07 16:00:00'),('Nov1','2026-10-31 16:00:00');
CREATE TEMP TABLE stage_stock AS
 WITH seq AS (
 SELECT s.label,s.at,p.*,count(h.loan_id) AS any_n,sum(h.t>=p.ready) AS valid_n,
 min(CASE WHEN h.t>=p.ready THEN h.t END) AS first_t,max(CASE WHEN h.t>=p.ready THEN h.t END) AS last_t
 FROM landmarks s JOIN profiles p ON p.ready<s.at
 LEFT JOIN history h ON h.client_id=p.client_id AND h.t<s.at GROUP BY s.label,p.client_id
 ), stage AS (
 SELECT *, CASE WHEN first_t IS NULL THEN 'first'
  WHEN last_t<=datetime(at,'-60 days') THEN 'lapsed'
  WHEN valid_n=1 THEN 'second' ELSE 'repeat' END AS stage
 FROM seq
 )
 SELECT *,CASE stage
  WHEN 'first' THEN any_n=0 AND (marker IS NULL OR marker>=at)
  WHEN 'lapsed' THEN marker IS NULL OR marker>=at OR marker<=datetime(at,'-60 days')
  WHEN 'second' THEN any_n=valid_n AND (marker IS NULL OR marker>=at OR marker>=first_t)
  ELSE 1 END AS screened
 FROM stage;
CREATE TEMP VIEW reach_stock AS
 SELECT *, (SELECT MIN(CAST(c.cost_per_send_php AS REAL))
     FROM verified v JOIN costs c USING(channel)
     WHERE v.client_id=s.client_id AND v.delivered='1' AND v.t>=max(ready,datetime(at,'-60 days')) AND v.t<at
     AND (v.channel NOT IN ('push','inapp') OR uninstalled='False')) AS tariff,
 EXISTS(SELECT 1 FROM verified v WHERE v.client_id=s.client_id AND v.delivered='1'
     AND v.t>=max(ready,datetime(at,'-60 days')) AND v.t<at) AS prior_delivery,
 (SELECT MIN(h.t) FROM history h WHERE h.client_id=s.client_id AND h.t>=max(s.at,h.ready) AND h.t<datetime(s.at,'+30 days')) AS outcome
 FROM stage_stock s;
SELECT 'stock',label,stage,count(*),sum(screened),sum(screened AND is_delinquent='False'),
 sum(screened AND is_delinquent='False' AND opted_out='False'),
 sum(screened AND is_delinquent='False' AND opted_out='False' AND tariff IS NOT NULL),
 round(sum(CASE WHEN screened AND is_delinquent='False' AND opted_out='False' THEN tariff END),2)
 FROM reach_stock GROUP BY label,stage ORDER BY label,stage;
SELECT 'Nov baseline',stage,sum(screened),sum(screened AND outcome IS NOT NULL),
 sum(screened AND prior_delivery),sum(screened AND prior_delivery AND outcome IS NOT NULL),
 sum(screened AND prior_delivery AND EXISTS(SELECT 1 FROM verified v WHERE v.client_id=s.client_id AND v.delivered='1'
 AND v.t>=s.at AND v.t<datetime(s.at,'+30 days'))) AS during
 FROM reach_stock s WHERE label='Nov1' GROUP BY stage;
SELECT 'activation exposure',COUNT(*) FROM reach_stock s WHERE label='Dec8' AND stage='first' AND screened
 AND is_delinquent='False' AND opted_out='False' AND tariff IS NOT NULL
 AND EXISTS(SELECT 1 FROM verified v WHERE v.client_id=s.client_id AND v.delivered='1'
 AND v.campaign_id='activation_q4' AND v.t>=max(ready,datetime(at,'-60 days')) AND v.t<at
 AND (v.channel NOT IN ('push','inapp') OR uninstalled='False'));
CREATE TEMP TABLE dated_loans AS
 SELECT h.*, row_number() OVER(PARTITION BY client_id ORDER BY t,loan_id) AS seq,
 lead(t) OVER(PARTITION BY client_id ORDER BY t,loan_id) AS next_t,
 count(*) OVER(PARTITION BY client_id,t) AS ties
 FROM history h WHERE t>=ready AND t<'2026-12-08 16:00:00';
CREATE TEMP TABLE entrants AS
 WITH eligible_first AS (
 SELECT p.client_id,p.ready AS anchor FROM profiles p WHERE p.ready>='2026-08-31 16:00:00' AND p.ready<'2026-12-08 16:00:00'
 AND (p.marker IS NULL OR p.marker>=p.ready)
 AND NOT EXISTS(SELECT 1 FROM history h WHERE h.client_id=p.client_id AND h.t<p.ready)
 ), lapse AS (
 SELECT d.client_id, MIN(datetime(d.t,'+60 days')) AS anchor
 FROM dated_loans d JOIN profiles p USING(client_id)
 WHERE datetime(d.t,'+60 days')>='2026-08-31 16:00:00' AND datetime(d.t,'+60 days')<'2026-12-08 16:00:00'
 AND (next_t IS NULL OR next_t>=datetime(d.t,'+60 days'))
 AND (marker IS NULL OR marker<=d.t OR marker>=datetime(d.t,'+60 days'))
 GROUP BY d.client_id
 )
 SELECT 'first' AS stage,* FROM eligible_first
 UNION ALL SELECT 'second',d.client_id,d.t FROM dated_loans d JOIN profiles p USING(client_id)
 WHERE seq=1 AND ties=1 AND d.t>='2026-08-31 16:00:00' AND (marker IS NULL OR marker>=d.t)
 AND NOT EXISTS(SELECT 1 FROM history h WHERE h.client_id=d.client_id AND h.t<d.t)
 UNION ALL SELECT 'repeat',client_id,t FROM dated_loans WHERE seq=2 AND ties=1 AND t>='2026-08-31 16:00:00'
 UNION ALL SELECT 'lapsed',* FROM lapse;
CREATE TEMP VIEW entry_checks AS
 SELECT e.*,p.is_delinquent='False' AND p.opted_out='False' AS flags,
 EXISTS(SELECT 1 FROM verified v WHERE v.client_id=e.client_id AND v.delivered='1' AND v.t>=max(p.ready,datetime(e.anchor,'-60 days'))
 AND v.t<min('2026-12-08 16:00:00',datetime(e.anchor,'+30 days'))
 AND (v.channel NOT IN ('push','inapp') OR p.uninstalled='False')) AS lookahead_delivery,
 EXISTS(SELECT 1 FROM verified v WHERE v.client_id=e.client_id AND v.delivered='1' AND v.t>=max(p.ready,datetime(e.anchor,'-60 days'))
 AND v.t<e.anchor AND (v.channel NOT IN ('push','inapp') OR p.uninstalled='False')) AS prior_only,
 (SELECT MIN(h.t) FROM history h WHERE h.client_id=e.client_id AND h.t>=h.ready
 AND CASE WHEN e.stage IN ('second','repeat') THEN h.t>e.anchor ELSE h.t>=e.anchor END
 AND h.t<datetime(e.anchor,'+30 days')) AS outcome
 FROM entrants e JOIN profiles p USING(client_id);
SELECT 'flow',substr(datetime(anchor,'+8 hours'),1,7),stage,count(*),sum(flags),sum(flags AND lookahead_delivery),sum(flags AND prior_only),
 sum(flags AND lookahead_delivery AND datetime(anchor,'+30 days')<='2026-12-08 16:00:00'),
 sum(datetime(anchor,'+30 days')<='2026-12-08 16:00:00'),
 sum(datetime(anchor,'+30 days')<='2026-12-08 16:00:00' AND outcome IS NOT NULL)
 FROM entry_checks GROUP BY 2,3 ORDER BY 2,3;
SELECT 'early Nov first',count(*),sum(flags),sum(flags AND lookahead_delivery)
 FROM entry_checks WHERE stage='first' AND anchor>='2026-10-31 16:00:00' AND anchor<'2026-11-08 16:00:00';
WITH gaps AS (
 SELECT 'stock' AS cohort, (unixepoch(outcome)-unixepoch(at))/86400.0 AS d
 FROM reach_stock WHERE stage='first' AND label='Nov1' AND screened AND outcome IS NOT NULL
 UNION ALL
 SELECT 'entry',(unixepoch(outcome)-unixepoch(anchor))/86400.0 FROM entry_checks 
 WHERE stage='first' AND outcome IS NOT NULL AND datetime(anchor,'+30 days')<='2026-12-08 16:00:00'
 ), sorted AS (SELECT *,row_number() OVER(PARTITION BY cohort ORDER BY d) AS r,count(*) OVER(PARTITION BY cohort) AS n FROM gaps)
 SELECT 'median',cohort,count(*),round(avg(d),2) FROM sorted WHERE r IN ((n+1)/2,(n+2)/2) GROUP BY cohort;
SELECT 'November fixed 7d',stage,count(*) AS n,sum(flags),sum(flags AND EXISTS(
 SELECT 1 FROM verified v JOIN profiles p ON p.client_id=v.client_id 
 WHERE v.client_id=e.client_id AND v.delivered='1' AND v.t>=max(p.ready,datetime(e.anchor,'-60 days'))
 AND v.t<datetime(e.anchor,'+7 days')
 AND (v.channel NOT IN ('push','inapp') OR p.uninstalled='False'))) AS observed
 FROM entry_checks e WHERE anchor>='2026-10-31 16:00:00' AND anchor<'2026-11-30 16:00:00'
 GROUP BY stage;
SELECT 'Nov gross approvals',count(*) FROM profiles WHERE ready>='2026-10-31 16:00:00' AND ready<'2026-11-30 16:00:00';
SELECT 'stock cheapest channel costs',tariff,count(*) FROM reach_stock WHERE label='Dec8' AND stage='first'
 AND screened AND is_delinquent='False' AND opted_out='False' AND tariff IS NOT NULL GROUP BY tariff;
SELECT 'Nov first stock day7',sum(screened AND prior_delivery),
 sum(screened AND prior_delivery AND outcome<datetime(at,'+7 days'))
 FROM reach_stock WHERE label='Nov1' AND stage='first';

-- Final v2 reconciliation. All timestamps use the export's assumed UTC convention.
SELECT 'SQLite',sqlite_version();
SELECT 'post-cutoff loans',count(*),sum(CAST(principal AS REAL)>0)
 FROM loans WHERE availed_ts>='2026-12-08 16:00:00';
SELECT 'blank fields',
 (SELECT count(*) FROM users WHERE client_id='' OR signup_date=''),
 (SELECT count(*) FROM users WHERE approved_date=''),
 (SELECT count(*) FROM users WHERE is_delinquent='' OR opted_out='' OR uninstalled=''),
 (SELECT count(*) FROM loans WHERE loan_id='' OR client_id='' OR availed_ts='' OR principal=''),
 (SELECT count(*) FROM comms WHERE send_id='' OR client_id='' OR send_ts='' OR delivered='');
SELECT 'send keys',count(*),count(DISTINCT send_id),
 (SELECT count(*) FROM (SELECT send_id FROM candidate_sends GROUP BY send_id HAVING count(*)>1))
 FROM candidate_sends;
SELECT 'snapshot boundaries',
 (SELECT count(*) FROM history WHERE t='2026-12-08 16:00:00'),
 (SELECT count(*) FROM verified WHERE t='2026-12-08 16:00:00');
SELECT 'November first approval day 7 delivery before first loan',count(*)
 FROM entry_checks e JOIN profiles p USING(client_id)
 WHERE stage='first' AND anchor>='2026-10-31 16:00:00' AND anchor<'2026-11-30 16:00:00' AND flags
 AND EXISTS(SELECT 1 FROM verified v WHERE v.client_id=e.client_id AND v.delivered='1'
 AND v.t>=p.ready AND v.t<min(datetime(e.anchor,'+7 days'),coalesce(e.outcome,'2026-12-08 16:00:00'))
 AND (v.channel NOT IN ('push','inapp') OR p.uninstalled='False'));

CREATE TEMP TABLE brief_stock AS SELECT *
 FROM reach_stock WHERE label='Dec8' AND screened AND is_delinquent='False'
 AND opted_out='False' AND tariff IS NOT NULL;
CREATE TEMP VIEW brief_inputs AS SELECT
 (SELECT count(*) FROM brief_stock WHERE stage='first') AS n,
 (SELECT 2*sum(tariff) FROM brief_stock WHERE stage='first') AS send_cost,
 (SELECT count(*) FROM reach_stock WHERE label='Dec8' AND stage='first' AND screened) AS screened,
 (SELECT count(*) FROM entrants WHERE stage='first' AND anchor>='2026-10-31 16:00:00'
     AND anchor<'2026-11-30 16:00:00') AS november_entrants,
 (SELECT avg(outcome IS NOT NULL) FROM reach_stock WHERE label='Nov1' AND stage='first'
     AND screened AND prior_delivery) AS p_stock,
 (SELECT avg(coalesce(outcome<datetime(at,'+7 days'),0)) FROM reach_stock
     WHERE label='Nov1' AND stage='first' AND screened AND prior_delivery) AS p_stock_day7,
 (SELECT avg(outcome IS NOT NULL) FROM entry_checks WHERE stage='first'
     AND datetime(anchor,'+30 days')<='2026-12-08 16:00:00') AS p_new;
SELECT 'value and break-even',n,send_cost,n*.01*350,n*.01*350-send_cost,
 n*.03*350-send_cost,100*send_cost/(n*350),
 100*(send_cost/n+300*p_stock_day7)/(350-300),
 100*(send_cost/n+300*p_stock_day7)/350
 FROM brief_inputs;

-- Equal arms, two-proportion normal approximation at two-sided alpha .05 and
-- power .80. The opposite-tail rejection probability is negligible here.
CREATE TEMP VIEW power_inputs AS
 SELECT 'stock' AS population,p_stock AS p0 FROM brief_inputs
 UNION ALL SELECT 'new',p_new FROM brief_inputs;
CREATE TEMP VIEW power_target AS
 WITH rates AS (SELECT *,p0+.03 AS p1,p0+.015 AS pooled FROM power_inputs)
 SELECT population,p0,ceil(pow(1.95996398454*sqrt(2*pooled*(1-pooled))
   +.84162123357*sqrt(p0*(1-p0)+p1*(1-p1)),2)/pow(.03,2)) AS per_arm FROM rates;
SELECT 'target per arm',population,p0,per_arm FROM power_target;
WITH RECURSIVE lifts(i) AS (SELECT 1 UNION ALL SELECT i+1 FROM lifts WHERE i<10000),
 rates AS (SELECT population,p0,i/100000.0 AS lift,p0+i/100000.0 AS p1,p0+i/200000.0 AS pooled
 FROM power_inputs CROSS JOIN lifts)
SELECT 'mde pp at 50/50',population,100*min(lift) FROM rates,brief_inputs
 WHERE lift>= (1.95996398454*sqrt(2*pooled*(1-pooled))
 +.84162123357*sqrt(p0*(1-p0)+p1*(1-p1)))/sqrt(n/2.0) GROUP BY population;

WITH enroll AS (
 SELECT n,send_cost,november_entrants*1.0*n/screened AS rate,2*per_arm AS target
 FROM brief_inputs JOIN power_target ON population='new'
)
SELECT 'enrollment and value',rate,target,(target-n)/rate,(target-n)/300.0,
 target/rate,target/300.0,ceil(target-4*rate),ceil((target-n)/4.0),
 12*rate*(.03*350-send_cost/n),12*300*(.03*350-send_cost/n),target*.01*350
 FROM enroll;

-- First-loan repayment due-date visibility at the conversion read, historical stock.
SELECT 'stock converter due dates',count(*),count(DISTINCT s.client_id),
 sum(l.due_date=''),sum(l.due_date>=datetime(s.at,'+30 days')),
 min((unixepoch(l.due_date)-unixepoch(l.availed_ts))/86400.0),
 max((unixepoch(l.due_date)-unixepoch(l.availed_ts))/86400.0)
 FROM reach_stock s JOIN loans l ON l.client_id=s.client_id AND l.availed_ts=s.outcome
 AND CAST(l.principal AS REAL)>0
 WHERE s.label='Nov1' AND s.stage='first' AND s.screened AND s.prior_delivery;
