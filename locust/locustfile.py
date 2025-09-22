from locust import HttpUser, task, between

class SleepUser(HttpUser):
    wait_time = between(0.5, 1)

    @task
    def sleep_endpoint(self):
        self.client.get("/sleep/")
