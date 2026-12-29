from locust import HttpUser, between, task


class InventarioUser(HttpUser):

    wait_time = between(1, 3)

    @task(3)
    def consultar_login(self):
        self.client.get("/login", name="GET /login")

    @task(1)
    def consultar_inventario(self):
        with self.client.get(
            "/",
            name="GET / (sin autenticacion)",
            allow_redirects=False,
            catch_response=True,
        ) as respuesta:
            if respuesta.status_code == 302:
                respuesta.success()
            else:
                respuesta.failure(
                    f"Respuesta inesperada: {respuesta.status_code}"
                )
