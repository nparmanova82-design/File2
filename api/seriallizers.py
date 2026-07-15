from rest_framework.serializers import ModelSerializer
from .models import Mahsulot

class MahsulotSerializer(ModelSerializer):
    class Meta:
        model = Mahsulot
        fields = ['id', 'name', 'description', 'price', 'created_at']
        read_only_fields = ['id', 'created_at']