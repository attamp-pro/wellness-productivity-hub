import crud


crud.add_user('Abhishek', 'abhishek@example.com', '1234')
crud.add_task(1, 'Study DBMS', 'Finish ER Diagrams', '2025-11-05', 'Pending')
crud.log_mood(1, '2025-11-01', 7, 'Feeling productive today!')
crud.log_learning(1, 'SQL Joins', 60, '2025-11-02')
print('Sample data inserted!')