from django.shortcuts import render
import json
from .models import Employee
from django.views.decorators.csrf import csrf_exempt
from django.forms.models import model_to_dict
from django.http import HttpResponse

# Create your views here.
@csrf_exempt
def emp_list(request):
    if request.method == 'POST':
        data = request.body
        data = json.loads(data)
        Employee.objects.create(emp_name=data['emp_name'], emp_code=data['emp_code'], emp_dep=data['emp_dep'])
        js_res = {'msg':'Employee data is saved!'}
        js_res = json.dumps(js_res) 
        return HttpResponse(js_res,content_type='application/json')
    all_data = Employee.objects.all()
    all_data = list(all_data.values())
    json_res = json.dumps(all_data)
    return HttpResponse(json_res,content_type='application/json')

@csrf_exempt
def emp_detail(request, emp_id):
    if request.method == 'GET':
        emp = Employee.objects.get(id=emp_id)
        emp_dict = model_to_dict(emp)
        json_res = json.dumps(emp_dict)
        return HttpResponse(json_res,content_type='application/json')
    elif request.method == 'DELETE':
        emp = Employee.objects.get(id=emp_id)
        emp.delete()
        js_res = {'msg':'Employee record deleted!'}
        js_res = json.dumps(js_res)
        return HttpResponse(js_res,content_type='application/json')
    elif request.method == 'PUT':
        emp = Employee.objects.get(id=emp_id)
        py_data = json.loads(request.body)
        emp.emp_name = py_data['emp_name']
        emp.emp_code = py_data['emp_code']
        emp.emp_dep = py_data['emp_dep']
        emp.save()
        res = {"msg":'Employee record updated!'}
        res = json.dumps(res)
        return HttpResponse(res,content_type = 'application/json')
    elif request.method == 'PATCH':
        emp = Employee.objects.get(id=emp_id)
        py_data = json.loads(request.body)
        if 'emp_name' in py_data:
            emp.emp_name = py_data['emp_name']
        if 'emp_code' in py_data:
            emp.emp_code = py_data['emp_code']
        if 'emp_dep' in py_data:
            emp.emp_dep = py_data['emp_dep']
        emp.save()
        res = {"msg":'Employee record partially updated!'}
        res = json.dumps(res)
        return HttpResponse(res,content_type = 'application/json')