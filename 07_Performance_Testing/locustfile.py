"""Нагрузочный тест Restful-Booker API на Locust.

Запуск:
    locust -f locustfile.py --host=https://restful-booker.herokuapp.com
    locust -f locustfile.py --host=https://restful-booker.herokuapp.com \
        --headless -u 50 -r 5 -t 2m --html report.html
"""

from locust import HttpUser, between, task

BOOKING_PAYLOAD = {
    "firstname": "Ivan",
    "lastname": "Petrov",
    "totalprice": 111,
    "depositpaid": True,
    "bookingdates": {"checkin": "2026-01-01", "checkout": "2026-01-10"},
    "additionalneeds": "Breakfast",
}


class BookerUser(HttpUser):
    """Типичный пользователь API: читает список, открывает карточку, создаёт бронь."""

    wait_time = between(1, 3)

    @task(3)
    def list_bookings(self):
        """Чтение списка бронирований — самый частый сценарий (вес 3)."""
        with self.client.get("/booking", catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"Expected 200, got {response.status_code}")
            elif not isinstance(response.json(), list):
                response.failure("Response is not a list")
            else:
                response.success()

    @task(2)
    def get_booking_by_id(self):
        """Получение бронирования по ID."""
        with self.client.get("/booking/1", catch_response=True) as response:
            if response.status_code not in (200, 404):
                response.failure(f"Unexpected status {response.status_code}")
            else:
                response.success()

    @task(1)
    def create_booking(self):
        """Создание бронирования с проверкой структуры ответа."""
        with self.client.post(
            "/booking", json=BOOKING_PAYLOAD, catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"Expected 200, got {response.status_code}")
                return
            body = response.json()
            if "bookingid" not in body or "booking" not in body:
                response.failure("Response missing 'bookingid' or 'booking'")
            else:
                response.success()

    @task(1)
    def health_check(self):
        """Проверка доступности сервиса."""
        self.client.get("/ping")
