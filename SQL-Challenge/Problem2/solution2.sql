with i_cte as( 
    select
    max(case when income='basic' then percentage end) as b_p,
    max(case when income='allowance' then percentage end) as a_p,
    max(case when income='others' then percentage end) as o_p
   from Income
),
d_cte as (
    select
    max(case when deduction='insurance' then percentage end) as i_p,
    max(case when deduction='health' then percentage end) as he_p,
    max(case when deduction='house' then percentage end) as ho_p
    from deduction
)
select s.emp_name,
    s.base_salary * i.b_p / 100 as Basic,
    s.base_salary * i.a_p / 100 as Allowance ,
    s.base_salary * i.o_p / 100 as Others,

    (s.base_salary * i.b_p / 100) +
    (s.base_salary * i.a_p / 100) +
    (s.base_salary * i.o_p / 100) as gross,

    s.base_salary * d.i_p / 100 as insurance,
    s.base_salary * d.he_p / 100 as health,
    s.base_salary * d.ho_p / 100 as house,

    (s.base_salary * d.i_p  / 100) +
    (s.base_salary * d.he_p / 100) +
    (s.base_salary * d.ho_p / 100) as deductions,

    ((s.base_salary * i.b_p / 100) +
    (s.base_salary * i.a_p / 100) +
    (s.base_salary * i.o_p / 100))  
     -  
    ((s.base_salary * d.i_p  / 100) +
    (s.base_salary * d.he_p / 100) +
    (s.base_salary * d.ho_p / 100)) as net_pay
    
from salary s cross join i_cte i cross join d_cte d
order by s.emp_name;