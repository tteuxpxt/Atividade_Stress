from locust import HttpUser, task, between


class JogadorUser(HttpUser):

    wait_time = between(2, 4)

    @task
    def buscar_jogadores(self):

        self.client.get("/users")