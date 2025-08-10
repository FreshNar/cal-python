from typing import List

from cal.models.schedule import Schedule
from cal.routes import Routes


class ScheduleAPI:
    """
    Schedules API for managing user availability schedules.
    """

    def __init__(self, client):
        self.client = client
        self.routes = Routes()

    def list(self) -> List[Schedule]:
        response = self.client._request("GET", self.routes.schedule.list())
        if isinstance(response, list):
            return [Schedule.model_validate(item) for item in response]
        return [Schedule.model_validate(response)]

    def get(self, scheduleId: int) -> Schedule:
        response = self.client._request("GET", self.routes.schedule.get(scheduleId))
        return Schedule.model_validate(response)