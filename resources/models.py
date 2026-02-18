from django.db import models

class Resource(models.Model):
    RESOURCE_TYPES = [
        ('Bed', 'Bed'),
        ('Equipment', 'Equipment'),
        ('Staff', 'Staff'),
    ]

    name = models.CharField(max_length=100)
    resource_type = models.CharField(max_length=20, choices=RESOURCE_TYPES)
    availability = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.resource_type})"
