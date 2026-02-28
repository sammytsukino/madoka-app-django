import json
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView, DeleteView, DetailView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.db.models import Avg, Count
from django.db.models.functions import Lower

from .forms import MagicalGirlForm, WitchForm, FamiliarForm
from .models import MagicalGirl, Witch, Familiar


class MagicalGirlCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'madokaapp.add_magicalgirl'
    model = MagicalGirl
    form_class = MagicalGirlForm
    template_name = 'madokaapp/form.html'
    success_url = reverse_lazy('magicalgirl_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cancel_url'] = reverse_lazy('magicalgirl_list')
        context['form_entity'] = 'MAGICAL GIRL'
        context['form_submit_class'] = 'bg-pink-500'
        return context


class MagicalGirlList(ListView):
    model = MagicalGirl
    context_object_name = 'magicalgirl_list'
    template_name = 'madokaapp/list_magicalgirl.html'
    paginate_by = 5

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(name__icontains=query)
        sort = self.request.GET.get('sort', 'name')
        if sort in ['name', 'soul_gem_color', 'weapon', 'power_level', 'contract_date']:
            if sort in ['name', 'soul_gem_color', 'weapon']:
                queryset = queryset.order_by(Lower(sort))
            else:
                queryset = queryset.order_by(sort)
        return queryset


class MagicalGirlDetail(LoginRequiredMixin, DetailView):
    model = MagicalGirl
    template_name = 'madokaapp/detail_magicalgirl.html'
    context_object_name = 'magicalgirl'


class MagicalGirlUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'madokaapp.change_magicalgirl'
    model = MagicalGirl
    form_class = MagicalGirlForm
    template_name = 'madokaapp/form.html'
    success_url = reverse_lazy('magicalgirl_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cancel_url'] = reverse_lazy('magicalgirl_detail', kwargs={'pk': self.object.pk})
        context['form_entity'] = 'MAGICAL GIRL'
        context['form_submit_class'] = 'bg-pink-500'
        return context


class MagicalGirlDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'madokaapp.delete_magicalgirl'
    model = MagicalGirl
    template_name = 'madokaapp/confirm_delete.html'
    success_url = reverse_lazy('magicalgirl_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cancel_url'] = reverse_lazy('magicalgirl_list')
        return context


class WitchCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'madokaapp.add_witch'
    model = Witch
    form_class = WitchForm
    template_name = 'madokaapp/form.html'
    success_url = reverse_lazy('witch_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cancel_url'] = reverse_lazy('witch_list')
        context['form_entity'] = 'WITCH'
        context['form_submit_class'] = 'bg-purple-600'
        return context


class WitchList(ListView):
    model = Witch
    context_object_name = 'witch_list'
    template_name = 'madokaapp/list_witch.html'
    paginate_by = 5

    def get_queryset(self):
        return super().get_queryset().order_by('name')


class WitchDetail(LoginRequiredMixin, DetailView):
    model = Witch
    template_name = 'madokaapp/detail_witch.html'
    context_object_name = 'witch'


class WitchUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'madokaapp.change_witch'
    model = Witch
    form_class = WitchForm
    template_name = 'madokaapp/form.html'
    success_url = reverse_lazy('witch_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cancel_url'] = reverse_lazy('witch_detail', kwargs={'pk': self.object.pk})
        context['form_entity'] = 'WITCH'
        context['form_submit_class'] = 'bg-purple-600'
        return context


class WitchDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'madokaapp.delete_witch'
    model = Witch
    template_name = 'madokaapp/confirm_delete.html'
    success_url = reverse_lazy('witch_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cancel_url'] = reverse_lazy('witch_list')
        return context


class FamiliarCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'madokaapp.add_familiar'
    model = Familiar
    form_class = FamiliarForm
    template_name = 'madokaapp/form.html'
    success_url = reverse_lazy('familiar_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cancel_url'] = reverse_lazy('familiar_list')
        context['form_entity'] = 'FAMILIAR'
        context['form_submit_class'] = 'bg-emerald-500'
        return context


class FamiliarList(ListView):
    model = Familiar
    context_object_name = 'familiar_list'
    template_name = 'madokaapp/list_familiar.html'
    paginate_by = 5

    def get_queryset(self):
        return super().get_queryset().order_by('name')


class FamiliarDetail(LoginRequiredMixin, DetailView):
    model = Familiar
    template_name = 'madokaapp/detail_familiar.html'
    context_object_name = 'familiar'


class FamiliarUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'madokaapp.change_familiar'
    model = Familiar
    form_class = FamiliarForm
    template_name = 'madokaapp/form.html'
    success_url = reverse_lazy('familiar_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cancel_url'] = reverse_lazy('familiar_detail', kwargs={'pk': self.object.pk})
        context['form_entity'] = 'FAMILIAR'
        context['form_submit_class'] = 'bg-emerald-500'
        return context


class FamiliarDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'madokaapp.delete_familiar'
    model = Familiar
    template_name = 'madokaapp/confirm_delete.html'
    success_url = reverse_lazy('familiar_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cancel_url'] = reverse_lazy('familiar_list')
        return context


def index(request):
    return render(request, 'madokaapp/index.html')


def stats(request):
    mg_by_weapon = MagicalGirl.objects.values('weapon').annotate(count=Count('id')).order_by('-count')
    weapon_labels = [dict(MagicalGirl.WEAPON_CHOICES).get(w['weapon'], w['weapon']) for w in mg_by_weapon]
    weapon_values = [w['count'] for w in mg_by_weapon]

    witches_by_barrier = Witch.objects.values('barrier_type').annotate(count=Count('id')).order_by('-count')
    barrier_labels = [dict(Witch.BARRIER_CHOICES).get(b['barrier_type'], b['barrier_type']) for b in witches_by_barrier]
    barrier_values = [b['count'] for b in witches_by_barrier]

    familiars_by_type = Familiar.objects.values('creature_type').annotate(count=Count('id')).order_by('-count')
    familiar_type_labels = [dict(Familiar.CREATURE_TYPE_CHOICES).get(f['creature_type'], f['creature_type']) for f in familiars_by_type]
    familiar_type_values = [f['count'] for f in familiars_by_type]

    avg_power = MagicalGirl.objects.aggregate(avg=Avg('power_level'))['avg']

    avg_danger = Witch.objects.aggregate(avg=Avg('danger_level'))['avg']

    defeated_counts = Witch.objects.values('defeated').annotate(count=Count('id'))
    defeated_labels = ['Defeated' if d['defeated'] else 'Not defeated' for d in defeated_counts]
    defeated_values = [d['count'] for d in defeated_counts]

    top_power = MagicalGirl.objects.order_by('-power_level').first()

    entity_labels = ['Magical Girls', 'Witches', 'Familiars']
    entity_values = [
        MagicalGirl.objects.count(),
        Witch.objects.count(),
        Familiar.objects.count(),
    ]

    text_stats = [
        ('Average power level (magical girls)', avg_power),
        ('Average danger level (witches)', avg_danger),
        ('Magical girl with highest power', f'{top_power.name} ({top_power.power_level})' if top_power else 'N/A'),
    ]

    return render(request, 'madokaapp/stats.html', {
        'weapon_labels': json.dumps(weapon_labels),
        'weapon_values': json.dumps(weapon_values),
        'barrier_labels': json.dumps(barrier_labels),
        'barrier_values': json.dumps(barrier_values),
        'familiar_type_labels': json.dumps(familiar_type_labels),
        'familiar_type_values': json.dumps(familiar_type_values),
        'avg_power': avg_power,
        'avg_danger': avg_danger,
        'defeated_labels': json.dumps(defeated_labels),
        'defeated_values': json.dumps(defeated_values),
        'top_power': top_power,
        'entity_labels': json.dumps(entity_labels),
        'entity_values': json.dumps(entity_values),
        'text_stats': text_stats,
    })


def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        try:
            client_group = Group.objects.get(name='Client')
            user.groups.add(client_group)
        except Group.DoesNotExist:
            pass
        return redirect('login')
    return render(request, 'madokaapp/register.html', {'form': form})
