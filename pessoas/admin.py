from django.contrib import admin
from pessoas.models import Cliente
# Register your models here.

class Clientes(admin.ModelAdmin):
    list_display = ('nome', 'idade', 'pontos')
    list_display_links = ('nome', 'pontos')
    list_per_page = 20
    search_fields = ('nome', )
    
admin.site.register(Cliente, Clientes)