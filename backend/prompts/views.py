from django.shortcuts import render

# Create your views here.
#The view is where your request handling logic resides. It acts as the orchestrator, taking the incoming request, using the serializer for validation, calling your prompt enhancement engine, and then using another serializer to format the response.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from prompts.serializers import PromptEnhancementInputSerializer, PromptEnhancementOutputSerializer
from prompts.gemini import enhance_prompt_with_gemini

class PromptEnhancerAPIView(APIView):
    def post(self, request, *args, **kwargs):
        input_serializer = PromptEnhancementInputSerializer(data=request.data)
        if not input_serializer.is_valid():
            return Response(input_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        simple_prompt = input_serializer.validated_data['simple_prompt']

        enhanced_prompt = enhance_prompt_with_gemini(simple_prompt)
        response_data = {
            "original_prompt": simple_prompt,
            "enhanced_prompt": enhanced_prompt
        }
        output_serializer = PromptEnhancementOutputSerializer(data=response_data)

        if not output_serializer.is_valid():
            return Response(
                {"detail": "Internal server error: Failed to serialize enhanced prompt."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return Response(output_serializer.data, status=status.HTTP_200_OK)
