from rest_framework import serializers
from .models import Keyword, ContentItem, Flag



class KeywordSerializer(serializers.ModelSerializer):
    class Meta:
        model = Keyword
        fields = ['id', 'name']


class ContentItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentItem
        fields = ['id', 'title', 'body', 'source', 'last_updated']


class FlagSerializer(serializers.ModelSerializer):
    keyword = serializers.StringRelatedField(source='keyword.name', read_only=True)
    content_item = serializers.StringRelatedField()

    class Meta:
        model = Flag
        fields = ['id', 'keyword', 'content_item', 'score', 'status', 'reviewed_at', 'last_updated_at_review']

class FlagSerializer(serializers.ModelSerializer):
    keyword_name = serializers.CharField(source='keyword.name', read_only=True)
    content_item_title = serializers.CharField(source='content_item.title', read_only=True)

    class Meta:
        model = Flag
        fields = [
            'id', 'keyword_name', 'content_item_title',
            'score', 'status', 'reviewed_at', 'last_updated_at_review'
        ]


class FlagUpdateSerializer(serializers.ModelSerializer):
    status = serializers.CharField()
    class Meta:
        model = Flag
        fields = ['status']

    def validate_status(self, value):
        if value not in ['pending', 'relevant', 'irrelevant']:
            raise serializers.ValidationError("Invalid status value.")
        return value