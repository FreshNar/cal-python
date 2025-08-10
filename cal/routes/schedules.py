from cal.urls.schedules import SCHEDULE_ROUTES


class ScheduleRoutes:
    """
    A class to manage schedules routes.
    """

    @staticmethod
    def list():
        return SCHEDULE_ROUTES["list"]

    @staticmethod
    def get(scheduleId: int):
        return SCHEDULE_ROUTES["get"].format(scheduleId=scheduleId)