from django.shortcuts import render

# Create your views here.
def index(request):
    template_data = {};template_data['title'] = 'Movies Store'                  ##This textbook has a lot of typos. The ; was needed for it to function
    return render(request, 'home/index.html', {'template_data': template_data})
def about(request):
    template_data = {};template_data['title'] = 'About'
    return render(request, 'home/about.html', {'template_data': template_data})