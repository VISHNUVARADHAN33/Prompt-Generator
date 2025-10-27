from django.urls import path
from prompts.views import PromptEnhancerAPIView

urlpatterns = [
    path('enhance-prompt/', PromptEnhancerAPIView.as_view(), name='enhance_prompt'),
]