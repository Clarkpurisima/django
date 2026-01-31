from django.db import models

class Students(models.Model):
    s_id = models.CharField(max_length=50)
    s_name = models.CharField(max_length=100)
    s_dept = models.CharField(max_length=100)

    def __str__(self):
        return self.s_name