from django.db import models

class Fan(models.Model):
    nomi=models.CharField(max_length=100)
    rasmi=models.ImageField(upload_to="images/")
    def __str__(self):
        return self.nomi
    class Meta:
        verbose_name_plural = "Fan"
class Savol(models.Model):
    matn = models.TextField("Savol matni")

    def __str__(self):
        return self.matn[:50]  # Birinchi 50 ta belgini ko'rsatish


class Javob(models.Model):
    savol = models.ForeignKey(Savol, on_delete=models.CASCADE, related_name='javoblar')
    matn = models.CharField("Javob matni", max_length=255)
    togri = models.BooleanField("To'g'ri javob", default=False)

    def __str__(self):
        return f"{self.matn} ({'Toʻgʻri' if self.togri else 'Notoʻgʻri'})"


class Student(models.Model):
    id = models.AutoField(primary_key=True)
    FISh = models.CharField(max_length=100)
    seriya=models.CharField(max_length=100)
    raqami=models.IntegerField(default=0)
    sinf=models.CharField(max_length=100)
    school=models.CharField(max_length=100)

    def __str__(self):
        return self.FISh
    class Meta:
        verbose_name_plural = 'Student'
