from django.shortcuts import render
from .models import todo, ProductStore
from django.shortcuts import get_object_or_404
from .forms import ProductForm

# Create your views here.

def home(request):
    todoData= todo.objects.all()  
    # list
    return render(request,'home.html',{ 'data': todoData})

def details(request , task_id):
    taskData = get_object_or_404(todo, pk=task_id )
    return render(request , 'details.html', {'todo':taskData})

def store(request):
    store=None
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product_list = form.cleaned_data['productList']
            store = ProductStore.objects.filter(ProductStore=product_list)
    else:
        form=ProductForm()
    return render(request, 'store.html',{'stores':store,'form':form})