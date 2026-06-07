from django.shortcuts import render, redirect, get_object_or_404

from .models import Patient
from .forms import PatientForm
from .ai import predict_health


def dashboard(request):

    patients = Patient.objects.all()

    return render(
        request,
        'patients/dashboard.html',
        {'patients': patients}
    )


def add_patient(request):

    if request.method == 'POST':

        form = PatientForm(request.POST)

        if form.is_valid():

            patient = form.save(commit=False)

            patient.remarks = predict_health(
                patient.glucose,
                patient.haemoglobin,
                patient.cholesterol
            )

            patient.save()

            return redirect('dashboard')

    else:
        form = PatientForm()

    return render(
        request,
        'patients/add_patient.html',
        {'form': form}
    )


def edit_patient(request, pk):

    patient = get_object_or_404(Patient, pk=pk)

    if request.method == 'POST':

        form = PatientForm(
            request.POST,
            instance=patient
        )

        if form.is_valid():

            patient = form.save(commit=False)

            patient.remarks = predict_health(
                patient.glucose,
                patient.haemoglobin,
                patient.cholesterol
            )

            patient.save()

            return redirect('dashboard')

    else:

        form = PatientForm(instance=patient)

    return render(
        request,
        'patients/edit_patient.html',
        {'form': form}
    )


def delete_patient(request, pk):

    patient = get_object_or_404(Patient, pk=pk)

    patient.delete()

    return redirect('dashboard')