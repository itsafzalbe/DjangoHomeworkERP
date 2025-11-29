from django.db import models

class OTMs(models.Model):
    otm_id = models.AutoField(primary_key=True)
    otm_name = models.CharField(max_length=100)
    otm_email = models.EmailField()
    otm_phone_number = models.CharField(max_length=20)
    otm_address = models.CharField(max_length=255)

    def __str__(self):
        return self.otm_name
    
    class Meta:
        verbose_name = 'OTM'
        verbose_name_plural = "OTMs"
        ordering = ['-otm_id']

class Groups(models.Model):
    group_id = models.AutoField(primary_key=True)
    group_name = models.CharField(max_length=100)
    group_field = models.CharField(max_length=100)
    otm_id = models.ForeignKey(OTMs, on_delete=models.CASCADE, related_name='groups')

    def __str__(self):
        return self.group_name
    
    class Meta:
        verbose_name = 'GROUP'
        verbose_name_plural = "GROUPs"
        ordering = ['-group_id']

class Students(models.Model):
    student_id = models.AutoField(primary_key=True)
    student_first_name = models.CharField(max_length=50)
    student_last_name = models.CharField(max_length=50)
    student_email = models.EmailField()
    student_phone_number = models.CharField(max_length=20)
    student_birth_year = models.IntegerField()
    student_image = models.ImageField(upload_to='students/', blank=True, null=True)
    group_id = models.ForeignKey(Groups, on_delete=models.CASCADE, related_name='student')

    def __str__(self):
        return f"{self.student_first_name} {self.student_last_name}"
    
    class Meta:
        verbose_name = 'STUDENT'
        verbose_name_plural = "STUDENTs"
        ordering = ['-student_id']
