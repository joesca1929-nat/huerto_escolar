from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Cultivo

User = get_user_model()


class HuertoTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username="ana", password="Password123!")
        self.user2 = User.objects.create_user(username="luis", password="Password123!")
        self.cultivo_ana = Cultivo.objects.create(usuario=self.user1)

    def test_lista_requiere_login(self):
        response = self.client.get(reverse("lista_cultivos"))
        self.assertEqual(response.status_code, 302)

    def test_usuario_no_ve_cultivo_ajeno_404(self):
        self.client.login(username="luis", password="Password123!")
        response = self.client.get(
            reverse("detalle_cultivo", kwargs={"pk": self.cultivo_ana.pk})
        )
        self.assertEqual(response.status_code, 404)