select ul.name_osno, ul.userid 
from user_logs ul 
where ul.name_osno = '1' 
case
	WHEN ul.name_osno = '1' THEN 'бюджет'
	else ul.name_osno 
order by name_osno ;