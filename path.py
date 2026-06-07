# Усталюйце бібліятэку, калі яшчэ не ўсталявана:
# pip install cobra

from cobra.io import load_model
from cobra import Reaction, Metabolite

# ==================================================
# 1. ЗАГРУЗКА МАДЭЛІ E. COLI
# ==================================================
print("1. Загрузка мадэлі E. coli core model...")
model = load_model("textbook")
print(f"   Мадэль загружана. Рэакцый: {len(model.reactions)}, Метабалітаў: {len(model.metabolites)}")

# ==================================================
# 2. НАЛАДА АСЯРОДДЗЯ (АЭРОБНАЕ / АНАЭРОБНАЕ)
# ==================================================
print("\n2. Налада асяроддзя...")

# Атрымліваем рэакцыю абмену кіслародам
oxygen_exchange = model.reactions.EX_o2_e

# Задаём аэробныя ўмовы (кісларод даступны)
oxygen_exchange.lower_bound = -1000  # Максімальнае паглынанне
oxygen_exchange.upper_bound = 1000

print(f"   Кісларод: ніжняя мяжа = {oxygen_exchange.lower_bound}")

# ==================================================
# 3. ЗАДАННЕ МЭТАВАЙ ФУНКЦЫІ (МАКСІМІЗАЦЫЯ РОСТУ)
# ==================================================
print("\n3. Заданне мэтавай функцыі...")

# Звычайна мадэль ужо мае рэакцыю біямасы
biomass_reaction = model.reactions.Biomass_Ecoli_core
model.objective = biomass_reaction

print(f"   Мэта: максімізацыя {biomass_reaction.id}")

# ==================================================
# 4. ЗАПУСК FBA
# ==================================================
print("\n4. Запуск Flux Balance Analysis...")
solution = model.optimize()

# ==================================================
# 5. ВЫВАД ВЫНІКАЎ
# ==================================================
print("\n" + "="*50)
print("ВЫНІКІ СІМУЛЯЦЫІ")
print("="*50)

print(f"\n► Хуткасць росту (growth rate): {solution.objective_value:.4f} h⁻¹")

print("\n► Асноўныя патокі (fluxes):")
for reaction_id, flux in solution.fluxes.items():
    if abs(flux) > 0.01:  # паказваем толькі значныя патокі
        print(f"   {reaction_id:20} : {flux:8.4f}")

print("\n► Статус рашэння:", solution.status)
