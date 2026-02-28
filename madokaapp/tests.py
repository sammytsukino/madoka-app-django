from datetime import date

from django.test import Client, TestCase
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.urls import reverse

from madokaapp.forms import MagicalGirlForm, WitchForm, FamiliarForm
from madokaapp.models import MagicalGirl, Witch, Familiar


class MagicalGirlModelTest(TestCase):
    def test_correct_magicalgirl_minimal(self):
        mg = MagicalGirl.objects.create(
            name="Madoka",
            soul_gem_color="Pink",
            weapon="Bow",
        )
        mg.full_clean()
        self.assertEqual(mg.name, "Madoka")
        self.assertEqual(mg.power_level, 10)
        self.assertFalse(mg.is_witch)

    def test_name_too_short(self):
        mg = MagicalGirl(
            name="A",
            soul_gem_color="Red",
            weapon="Sword",
        )
        with self.assertRaises(Exception):
            mg.full_clean()

    def test_name_too_long(self):
        mg = MagicalGirl(
            name="x" * 51,
            soul_gem_color="Red",
            weapon="Sword",
        )
        with self.assertRaises(Exception):
            mg.full_clean()

    def test_power_level_invalid(self):
        mg = MagicalGirl(
            name="Homura",
            soul_gem_color="Purple",
            weapon="Gun",
            power_level=150,
        )
        with self.assertRaises(Exception):
            mg.full_clean()

    def test_with_wish(self):
        mg = MagicalGirl.objects.create(
            name="Sayaka",
            soul_gem_color="Blue",
            weapon="Sword",
            wish="Heal Kyosuke",
        )
        mg.full_clean()
        self.assertEqual(mg.wish, "Heal Kyosuke")


class WitchModelTest(TestCase):
    def setUp(self):
        self.mg = MagicalGirl.objects.create(
            name="Madoka",
            soul_gem_color="Pink",
            weapon="Bow",
        )

    def test_correct_witch_minimal(self):
        witch = Witch.objects.create(
            name="Gertrud",
            barrier_type="Labyrinth",
        )
        witch.full_clean()
        self.assertEqual(witch.name, "Gertrud")
        self.assertEqual(witch.danger_level, 5)

    def test_danger_level_invalid(self):
        witch = Witch(
            name="Gertrud",
            barrier_type="Labyrinth",
            danger_level=15,
        )
        with self.assertRaises(Exception):
            witch.full_clean()

    def test_witch_with_magical_girl(self):
        witch = Witch.objects.create(
            name="Oktavia",
            barrier_type="Labyrinth",
            magical_girl=self.mg,
        )
        witch.full_clean()
        self.assertEqual(witch.magical_girl, self.mg)

    def test_witch_name_too_short(self):
        witch = Witch(
            name="A",
            barrier_type="Labyrinth",
        )
        with self.assertRaises(Exception):
            witch.full_clean()

    def test_witch_defeated(self):
        witch = Witch.objects.create(
            name="Gertrud",
            barrier_type="Labyrinth",
            defeated=True,
        )
        witch.full_clean()
        self.assertTrue(witch.defeated)


class FamiliarModelTest(TestCase):
    def setUp(self):
        self.witch = Witch.objects.create(
            name="Gertrud",
            barrier_type="Labyrinth",
        )

    def test_correct_familiar(self):
        fam = Familiar.objects.create(
            name="Anthony",
            witch=self.witch,
            creature_type="Minion",
        )
        fam.full_clean()
        self.assertEqual(fam.name, "Anthony")
        self.assertEqual(fam.strength, 5)

    def test_strength_invalid(self):
        fam = Familiar(
            name="Anthony",
            witch=self.witch,
            creature_type="Minion",
            strength=200,
        )
        with self.assertRaises(Exception):
            fam.full_clean()

    def test_name_too_long(self):
        fam = Familiar(
            name="x" * 41,
            witch=self.witch,
            creature_type="Minion",
        )
        with self.assertRaises(Exception):
            fam.full_clean()

    def test_evolved_familiar(self):
        fam = Familiar.objects.create(
            name="Boss",
            witch=self.witch,
            creature_type="Boss",
            is_evolved=True,
        )
        fam.full_clean()
        self.assertTrue(fam.is_evolved)

    def test_familiar_requires_witch(self):
        fam = Familiar(
            name="Anthony",
            creature_type="Minion",
        )
        with self.assertRaises(Exception):
            fam.full_clean()


class MagicalGirlFormTest(TestCase):
    def test_valid_form(self):
        form = MagicalGirlForm(
            data={
                "name": "Madoka",
                "soul_gem_color": "Pink",
                "weapon": "Bow",
                "power_level": 10,
                "contract_date": "2020-01-01",
            }
        )
        self.assertTrue(form.is_valid(), form.errors)
        mg = form.save()
        self.assertEqual(mg.name, "Madoka")

    def test_empty_name(self):
        form = MagicalGirlForm(
            data={
                "name": "",
                "soul_gem_color": "Pink",
                "weapon": "Bow",
                "power_level": 10,
                "contract_date": "2020-01-01",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("name", form.errors)
        self.assertIn("The magical girl name is required", form.errors["name"])

    def test_power_level_out_of_range(self):
        form = MagicalGirlForm(
            data={
                "name": "Madoka",
                "soul_gem_color": "Pink",
                "weapon": "Bow",
                "power_level": 200,
                "contract_date": "2020-01-01",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("power_level", form.errors)

    def test_custom_error_message_max_length(self):
        form = MagicalGirlForm(
            data={
                "name": "x" * 51,
                "soul_gem_color": "Pink",
                "weapon": "Bow",
                "power_level": 10,
                "contract_date": "2020-01-01",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("name", form.errors)
        self.assertIn("The name must not exceed 50 characters", form.errors["name"])

    def test_full_form(self):
        form = MagicalGirlForm(
            data={
                "name": "Sayaka",
                "soul_gem_color": "Blue",
                "weapon": "Sword",
                "wish": "Heal him",
                "power_level": 50,
                "contract_date": "2020-01-01",
            }
        )
        self.assertTrue(form.is_valid())


class WitchFormTest(TestCase):
    def setUp(self):
        self.mg = MagicalGirl.objects.create(
            name="Madoka",
            soul_gem_color="Pink",
            weapon="Bow",
        )

    def test_valid_form(self):
        form = WitchForm(
            data={
                "name": "Gertrud",
                "barrier_type": "Labyrinth",
                "danger_level": 5,
                "last_seen": "2020-01-01",
            }
        )
        self.assertTrue(form.is_valid(), form.errors)

    def test_empty_name(self):
        form = WitchForm(
            data={
                "name": "",
                "barrier_type": "Labyrinth",
                "danger_level": 5,
                "last_seen": "2020-01-01",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("name", form.errors)

    def test_danger_level_invalid(self):
        form = WitchForm(
            data={
                "name": "Gertrud",
                "barrier_type": "Labyrinth",
                "danger_level": 99,
                "last_seen": "2020-01-01",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("danger_level", form.errors)

    def test_with_magical_girl(self):
        form = WitchForm(
            data={
                "name": "Oktavia",
                "barrier_type": "Labyrinth",
                "danger_level": 5,
                "magical_girl": self.mg.pk,
                "last_seen": "2020-01-01",
            }
        )
        self.assertTrue(form.is_valid(), form.errors)

    def test_custom_error_message(self):
        form = WitchForm(
            data={
                "name": "x" * 61,
                "barrier_type": "Labyrinth",
                "danger_level": 5,
                "last_seen": "2020-01-01",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("The name must not exceed 60 characters", str(form.errors["name"]))


class FamiliarFormTest(TestCase):
    def setUp(self):
        self.witch = Witch.objects.create(
            name="Gertrud",
            barrier_type="Labyrinth",
        )

    def test_valid_form(self):
        form = FamiliarForm(
            data={
                "name": "Anthony",
                "witch": self.witch.pk,
                "creature_type": "Minion",
                "strength": 5,
                "created_at": "2020-01-01",
            }
        )
        self.assertTrue(form.is_valid(), form.errors)

    def test_witch_required(self):
        form = FamiliarForm(
            data={
                "name": "Anthony",
                "creature_type": "Minion",
                "strength": 5,
                "created_at": "2020-01-01",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("witch", form.errors)
        self.assertIn("The familiar must belong to a witch", form.errors["witch"])

    def test_strength_invalid(self):
        form = FamiliarForm(
            data={
                "name": "Anthony",
                "witch": self.witch.pk,
                "creature_type": "Minion",
                "strength": -5,
                "created_at": "2020-01-01",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("strength", form.errors)

    def test_empty_name(self):
        form = FamiliarForm(
            data={
                "name": "",
                "witch": self.witch.pk,
                "creature_type": "Minion",
                "strength": 5,
                "created_at": "2020-01-01",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("name", form.errors)

    def test_custom_error_max_length(self):
        form = FamiliarForm(
            data={
                "name": "x" * 41,
                "witch": self.witch.pk,
                "creature_type": "Minion",
                "strength": 5,
                "created_at": "2020-01-01",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("The name must not exceed 40 characters", str(form.errors["name"]))


class MagicalGirlViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user_admin = User.objects.create_user(username="admin", password="admin")
        self.user_other = User.objects.create_user(username="other", password="other")

        self.admin_group = Group.objects.create(name="Admin")
        ct = ContentType.objects.get_for_model(MagicalGirl)
        for codename in ["add_magicalgirl", "change_magicalgirl", "delete_magicalgirl", "view_magicalgirl"]:
            perm = Permission.objects.get(codename=codename, content_type=ct)
            self.admin_group.permissions.add(perm)
        self.user_admin.groups.add(self.admin_group)

        self.mg = MagicalGirl.objects.create(
            name="Madoka",
            soul_gem_color="Pink",
            weapon="Bow",
        )

    def test_create_anon(self):
        response = self.client.get(reverse("magicalgirl_new"))
        self.assertEqual(response.status_code, 302)

    def test_create_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("magicalgirl_new"))
        self.assertEqual(response.status_code, 200)

    def test_detail_anon(self):
        response = self.client.get(reverse("magicalgirl_detail", kwargs={"pk": self.mg.pk}))
        self.assertEqual(response.status_code, 302)

    def test_detail_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("magicalgirl_detail", kwargs={"pk": self.mg.pk}))
        self.assertEqual(response.status_code, 200)

    def test_edit_anon(self):
        response = self.client.get(reverse("magicalgirl_edit", kwargs={"pk": self.mg.pk}))
        self.assertEqual(response.status_code, 302)

    def test_edit_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("magicalgirl_edit", kwargs={"pk": self.mg.pk}))
        self.assertEqual(response.status_code, 200)

    def test_delete_anon(self):
        response = self.client.get(reverse("magicalgirl_delete", kwargs={"pk": self.mg.pk}))
        self.assertEqual(response.status_code, 302)

    def test_delete_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("magicalgirl_delete", kwargs={"pk": self.mg.pk}))
        self.assertEqual(response.status_code, 200)


class WitchViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user_admin = User.objects.create_user(username="admin", password="admin")
        self.user_other = User.objects.create_user(username="other", password="other")

        self.admin_group = Group.objects.create(name="Admin")
        ct = ContentType.objects.get_for_model(Witch)
        for codename in ["add_witch", "change_witch", "delete_witch", "view_witch"]:
            perm = Permission.objects.get(codename=codename, content_type=ct)
            self.admin_group.permissions.add(perm)
        self.user_admin.groups.add(self.admin_group)

        self.witch = Witch.objects.create(
            name="Gertrud",
            barrier_type="Labyrinth",
        )

    def test_create_anon(self):
        response = self.client.get(reverse("witch_new"))
        self.assertEqual(response.status_code, 302)

    def test_create_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("witch_new"))
        self.assertEqual(response.status_code, 200)

    def test_detail_anon(self):
        response = self.client.get(reverse("witch_detail", kwargs={"pk": self.witch.pk}))
        self.assertEqual(response.status_code, 302)

    def test_detail_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("witch_detail", kwargs={"pk": self.witch.pk}))
        self.assertEqual(response.status_code, 200)

    def test_edit_anon(self):
        response = self.client.get(reverse("witch_edit", kwargs={"pk": self.witch.pk}))
        self.assertEqual(response.status_code, 302)

    def test_edit_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("witch_edit", kwargs={"pk": self.witch.pk}))
        self.assertEqual(response.status_code, 200)

    def test_delete_anon(self):
        response = self.client.get(reverse("witch_delete", kwargs={"pk": self.witch.pk}))
        self.assertEqual(response.status_code, 302)

    def test_delete_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("witch_delete", kwargs={"pk": self.witch.pk}))
        self.assertEqual(response.status_code, 200)


class FamiliarViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.witch = Witch.objects.create(name="Gertrud", barrier_type="Labyrinth")
        self.user_admin = User.objects.create_user(username="admin", password="admin")

        self.admin_group = Group.objects.create(name="Admin")
        ct = ContentType.objects.get_for_model(Familiar)
        for codename in ["add_familiar", "change_familiar", "delete_familiar", "view_familiar"]:
            perm = Permission.objects.get(codename=codename, content_type=ct)
            self.admin_group.permissions.add(perm)
        self.user_admin.groups.add(self.admin_group)

        self.familiar = Familiar.objects.create(
            name="Anthony",
            witch=self.witch,
            creature_type="Minion",
        )

    def test_create_anon(self):
        response = self.client.get(reverse("familiar_new"))
        self.assertEqual(response.status_code, 302)

    def test_create_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("familiar_new"))
        self.assertEqual(response.status_code, 200)

    def test_detail_anon(self):
        response = self.client.get(reverse("familiar_detail", kwargs={"pk": self.familiar.pk}))
        self.assertEqual(response.status_code, 302)

    def test_detail_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("familiar_detail", kwargs={"pk": self.familiar.pk}))
        self.assertEqual(response.status_code, 200)

    def test_edit_anon(self):
        response = self.client.get(reverse("familiar_edit", kwargs={"pk": self.familiar.pk}))
        self.assertEqual(response.status_code, 302)

    def test_edit_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("familiar_edit", kwargs={"pk": self.familiar.pk}))
        self.assertEqual(response.status_code, 200)

    def test_delete_anon(self):
        response = self.client.get(reverse("familiar_delete", kwargs={"pk": self.familiar.pk}))
        self.assertEqual(response.status_code, 302)

    def test_delete_admin(self):
        self.client.login(username="admin", password="admin")
        response = self.client.get(reverse("familiar_delete", kwargs={"pk": self.familiar.pk}))
        self.assertEqual(response.status_code, 200)


class ListIndexStatsViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        MagicalGirl.objects.create(name="Madoka", soul_gem_color="Pink", weapon="Bow")

    def test_magicalgirl_list_anon(self):
        response = self.client.get(reverse("magicalgirl_list"))
        self.assertEqual(response.status_code, 200)

    def test_magicalgirl_list_logged(self):
        User.objects.create_user(username="u", password="u")
        self.client.login(username="u", password="u")
        response = self.client.get(reverse("magicalgirl_list"))
        self.assertEqual(response.status_code, 200)

    def test_witch_list_anon(self):
        response = self.client.get(reverse("witch_list"))
        self.assertEqual(response.status_code, 200)

    def test_witch_list_logged(self):
        User.objects.create_user(username="u", password="u")
        self.client.login(username="u", password="u")
        response = self.client.get(reverse("witch_list"))
        self.assertEqual(response.status_code, 200)

    def test_familiar_list_anon(self):
        response = self.client.get(reverse("familiar_list"))
        self.assertEqual(response.status_code, 200)

    def test_familiar_list_logged(self):
        User.objects.create_user(username="u", password="u")
        self.client.login(username="u", password="u")
        response = self.client.get(reverse("familiar_list"))
        self.assertEqual(response.status_code, 200)

    def test_index_anon(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)

    def test_index_logged(self):
        User.objects.create_user(username="u", password="u")
        self.client.login(username="u", password="u")
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)

    def test_stats_anon(self):
        response = self.client.get(reverse("stats"))
        self.assertEqual(response.status_code, 200)

    def test_stats_logged(self):
        User.objects.create_user(username="u", password="u")
        self.client.login(username="u", password="u")
        response = self.client.get(reverse("stats"))
        self.assertEqual(response.status_code, 200)
