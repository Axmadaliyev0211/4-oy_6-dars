import psycopg2

db=psycopg2.connect(
    dbname='Base',
    user='postgres',
    host='localhost',
    password='12345'
)

cursor = db.cursor()

cursor.execute('''
    drop table if exists faculties cascade;
    drop table if exists departments cascade;
    drop table if exists teachers;
    
    create table if not exists faculties(
        facult_id serial primary key,
        facult_name varchar(100) not null
        );
        
    create table if not exists departments(
        depart_id serial primary key,
        depart_name varchar(100) not null,
        facult_id int references faculties(facult_id)
        );
        
    create table if not exists teachers(
        teach_id serial primary key,
        full_name varchar(100) not null,
        depart_id int references departments(depart_id),
        manager_id int references teachers(teach_id)
        );
        
        
    INSERT INTO faculties(facult_name) VALUES
    ('Engineering'),
    ('Mathematics'),
    ('Biology'),
    ('History'),
    ('Computer Science');
    
    
    INSERT INTO departments(depart_name, facult_id) VALUES
    ('Software Engineering', 5),
    ('Networks', 5),
    ('Applied Math', 2),
    ('Genetics', 3),
    ('Mechanical Engineering', 1);
    
    
    INSERT INTO teachers (full_name, depart_id, manager_id) VALUES
    ('Aliyev Bekzod', 1, NULL),
    ('Karimova Laylo', 1, 1),
    ('Saidov Jamshid', 2, 1),
    ('Abdullayeva Munisa', 3, NULL),
    ('Rakhimov Uktam', 3, 4),
    ('Murodova Dilnoza', 4, NULL),
    ('Tolipov Aziz', 5, 6);
''')


cursor.execute(''' 
               
    select *from departments 
    inner join faculties on departments.facult_id=faculties.facult_id
    inner join teachers on teachers.depart_id=departments.depart_id ; 
               
    ''')
inner=cursor.fetchall()
#print(inner)

cursor.execute(''' 
               
    select*from departments 
    left join faculties on departments.facult_id=faculties.facult_id
    left join teachers on teachers.depart_id=departments.depart_id 
    where departments.depart_id is not null; 
    
    ''')
left=cursor.fetchall()
#print(left)


cursor.execute(''' 
               
    select *from departments 
    right join faculties on departments.facult_id=faculties.facult_id
    right join teachers on teachers.depart_id=departments.depart_id ; 
               
    ''')
right=cursor.fetchall()
#print(right)

cursor.execute(''' 
               
    select *from departments 
    full join faculties on departments.facult_id=faculties.facult_id
    full join teachers on teachers.depart_id=departments.depart_id ; 
               
    ''')
full=cursor.fetchall()
#print(full)

cursor.execute('''
               
    select*from departments natural join faculties;           
               
    ''')

natural=cursor.fetchall()
#print(natural)


cursor.execute('''
               
    select*from departments cross join faculties;           
               
    ''')

cross=cursor.fetchall()
#print(cross)


cursor.execute('''
               
    select*from teachers as ustoz left join teachers on ustoz.teach_id=teachers.manager_id
    where teachers.teach_id is not null;
    
               
    ''')

self=cursor.fetchall()
print(self)

db.commit()
db.close()