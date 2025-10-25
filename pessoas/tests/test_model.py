from django.test import TestCase
from ..models import Cliente


class ModelClienteTestCase(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(
            nome = 'Teste de Nome',
            idade = 34,
            pontos = 9  
        )
        
    def test_verifica_atributos_cliente(self):
        """
            Teste que verifica do modelo de cliente
        """
        self.assertEqual(self.cliente.nome,'Teste de Nome')
        self.assertEqual(self.cliente.idade,34)
        self.assertEqual(self.cliente.pontos,9)