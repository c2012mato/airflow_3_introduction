from multiprocessing import context
from airflow.sdk import dag, task
from typing import  Any, Dict
@dag
def xcom_dag():

    @task
    def t1() -> Dict[str, Any]:
        my_val = 42
        my_sentence = "The answer to life, the universe and everything"
        # context['ti'].xcom_push(key='my_key', value=val)
        return {
            "my_val": my_val, # return value is automatically pushed to XCom
            "my_sentence": my_sentence
        }
    @task
    def t2(data: Dict[str, Any]):
        # context['ti'].xcom_pull(task_ids='t1', key='my_key')
        print(data['my_val'])
        print(data['my_sentence'])

    val = t1()
    t2(val)

xcom_dag()