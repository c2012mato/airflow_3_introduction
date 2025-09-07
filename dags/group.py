from airflow.sdk import dag, task, task_group

@dag
def group():

    @task
    def a():
        return 42

    @task_group(default_args={
        'retries': 2
    })
    def ny_group(val: int):

        @task
        def b(my_val: int):
            print(my_val + 42)

        @task_group(default_args={
            'retries': 3
        })
        def my_nested_group():

            @task
            def x():
                print('Task X')

            @task
            def y():
                print('Task Y')
            
            @task
            def c():
                print('Task C')

            c() >> x() >> y() 
    
        b(val) >> my_nested_group()

    val = a() 
    ny_group(val)

group()
