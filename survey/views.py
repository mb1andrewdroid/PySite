from django.shortcuts import render
from .forms import SurveyForm


def survey_view(request):
    success = False
    form_data = {}
    
    if request.method == 'POST':
        form = SurveyForm(request.POST)
        if form.is_valid():
            # В реальном проекте здесь можно сохранить в базу данных
            #  form.cleaned_data содержит валидированные данные
            form_data = form.cleaned_data
            success = True
            # Очищаем форму после успешной отправки
            form = SurveyForm()
    else:
        form = SurveyForm()
    
    return render(request, 'survey/index.html', {
        'form': form,
        'success': success,
        'form_data': form_data,
    })

