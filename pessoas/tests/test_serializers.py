from django.test import TestCase
from ..models import Cliente
from ..serializers import ClienteSerializer


class SerializerClienteTestCase(TestCase):
    def setUp(self):
        self.cliente = Cliente(
            nome = 'Teste de Nome',
            idade = 34,
            pontos = 9  
        )
        self.serializer_cliente = ClienteSerializer(instance = self.cliente)
        
    
    def test_verifica_campos_serializados_cliente(self):
        """
        Teste verificação serializer de clientes
        """
        dados = self.serializer_cliente.data
        self.assertEqual(set(dados.keys()), set(['id','nome', 'idade', 'pontos']))
        
    
    def test_verifica_conteudo_serializados_cliente(self):
        """
        Teste verificação serializer de clientes pelo conteudo
        """
        dados = self.serializer_cliente.data
        self.assertEqual(dados['nome'], self.cliente.nome)
        self.assertEqual(dados['idade'], self.cliente.idade)
        self.assertEqual(dados['pontos'], self.cliente.pontos)