# Task 5 - Mini-project: Activity planner

"""
Menu
1.Registrere og vise aktiviteter.
2.Søke etter tittel eller kategori.
3.Filtrere etter status.
4.Sortere etter dato eller varighet.
5.Markere en aktivitet som fullført.
6.Vise antall aktiviteter, samlet estimert tid og antall fullførte.
7.Lagre aktiviteter til fil og lese dem inn igjen.
8.Avslutte programmet.
"""

# Create Activity class with attributes
class Activity:
    def __init__(self, title, category, date, estimated_minutes, status):
        self.title = title
        self.category = category
        self.date = date
        self.estimated_minutes = estimated_minutes
        self.status = status

    # Method "show_info", inside the Activity-class
    def show_info(self):
        print(f"{self.title} - {self.category} - {self.date} - {self.estimated_minutes} - {self.status}")

# Create objects to the Activity class
activity = Activity("Swimming school", "Exercise", "2026-09-20", 30, "completed")
activity2 = Activity("Thai boxing", "Exercise", "2026-09-21", 60, "planned")
activity3 = Activity("Brazilian jiu jitsu", "Exercise", "2026-09-23", 60, "planned")
activity4 = Activity("Brazilian jiu jitsu", "Exercise", "2026-09-25", 60, "planned")


# Call the method, show activity info
activity.show_info()

# List for the activities
activities = [activity, activity2, activity3, activity4]


