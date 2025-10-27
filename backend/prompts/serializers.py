from rest_framework import serializers

class PromptEnhancementInputSerializer(serializers.Serializer):

    simple_prompt = serializers.CharField(
        max_length=2000, # Adjust max length as needed
    )

class PromptEnhancementOutputSerializer(serializers.Serializer):

    original_prompt = serializers.CharField(
        max_length=2000,
    )
    enhanced_prompt = serializers.CharField(
    )