from django.shortcuts import render
from django.http import JsonResponse
import openai
import json
from django.conf import settings

# Create your views here.
def index(request):
    return render(request, 'learning_platform/index.html')

def ask_ai(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_query = data.get('query', '')
            user_code = data.get('code', '')

            openai.api_key = settings.OPENAI_API_KEY

            prompt_string = f"You are a helpful and experienced coding tutor. Analyze the following code provided by the user and their question. Based on the code and the query, provide clear, constructive feedback, explain relevant concepts, suggest improvements, or answer the user's question. Your goal is to tailor your response to enhance the user's learning experience.\n\nUser Query: {user_query}\n\nCode:\n{user_code}"

            response = openai.ChatCompletion.create(
                model="gpt-4-turbo",
                messages=[
                    {"role": "user", "content": prompt_string}
                ]
            )
            ai_response = response.choices[0].message.content
            return JsonResponse({'status': 'success', 'message': ai_response})
        except json.JSONDecodeError:
            return JsonResponse({'status': 'error', 'message': 'Invalid JSON data.'}, status=400)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
    else:
        return JsonResponse({'status': 'error', 'message': 'Method Not Allowed'}, status=405)

def execute_code(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_code = data.get('code', '')
            # In a real application, you would execute the user_code securely here.
            # For now, we just return the received code.
            return JsonResponse({'status': 'success', 'output': f'Received code:\n{user_code}'})
        except json.JSONDecodeError:
            return JsonResponse({'status': 'error', 'message': 'Invalid JSON data.'}, status=400)
    else:
        return JsonResponse({'status': 'error', 'message': 'Method Not Allowed'}, status=405)
