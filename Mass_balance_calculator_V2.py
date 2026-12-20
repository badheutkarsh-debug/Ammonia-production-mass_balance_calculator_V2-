print("="*50)
print('   Ammonia Production    ')
print("="*50)
print()
print("Process : Ammonia production (Haber-Bosch process) ")
print("1.nitrogen reacts with hydrogen.")
print("2.ammonia is produced .")
print("3.some reactants may remain unreacted.")
print("4.unreacted gases can potentially be recycled. ")
#input
print()
print("A.Feed information")
print()
feeds=[]
material= " "
while material.lower()!="done":
    material=(input("Enter the Name of  material or done  :")).strip()
    if material.lower() != "done":
        Flow_rate=float(input("Enter the flow rate [kg/h] : "))
        purity=float(input("Enter the purity [%] :"))
        feeds.append([material.capitalize(),Flow_rate,purity])
    print(feeds)

print("B. Reaction calculation")
Total_feed=0
Total_pure_feed=0
for feed in feeds:
        print(feed)
        Total_feed=Total_feed +feed[1]
        pure_feed=feed[1]*feed[2]/100
        Total_pure_feed=Total_pure_feed+pure_feed
        print("Pure feed of ",feed[0],"=",pure_feed,"kg/h")
        print("Total inlet of = ",Total_feed,"kg/h")
        print("Total pure feed =",Total_pure_feed,"kg/h")
print()
print("CONVERSION")
print()
molecular_weight= {"Nitrogen": 28 , "Hydrogen" : 2}
molar_flows={}
for feed in feeds :
    mw=molecular_weight[feed[0]]
    pure_feed=feed[1]*feed[2]/100
    molar_flow= pure_feed / mw
    molar_flows[feed[0]]= molar_flow
    print('Molar Flow of',feed[0],"=",molar_flow,'kmol/h')
    print()
print(" N2 + 3H2 -> 2NH3 ")
print()
stoichiometric_coefficient={ "Nitrogen" : 1, "Hydrogen": 3}
ratio_N2=molar_flows["Nitrogen"]/stoichiometric_coefficient["Nitrogen"]
ratio_H2=molar_flows["Hydrogen"]/stoichiometric_coefficient["Hydrogen"]
if ratio_N2>ratio_H2:
    print("Hydrogen is the limiting reactant and nitrogen is the excess reactant. ")
    limiting_reactant="Hydrogen"
    limiting_ratio = ratio_H2
elif ratio_N2<ratio_H2:
    print("Nitrogen is the limiting reactant and Hydrogen is the excess reactant. ")
    limiting_reactant="Nitrogen"
    limiting_ratio =ratio_N2
else:
    print("Both reactants are in stoichiometric proportion.")
    limiting_reactant="Both"
    limiting_ratio =ratio_N2
print()
print()

conversion=float(input("enter the reactor conversion (%): "))
reaction_extent=limiting_ratio*conversion /100
n2_consumed=1*reaction_extent
h2_consumed=3*reaction_extent
nh3_generated=2*reaction_extent
n2_remaining=molar_flows["Nitrogen"]-n2_consumed
h2_remaining=molar_flows["Hydrogen"]-h2_consumed
def mass_flow(molar_flow,molecular_weight):
     return molar_flow*molecular_weight
n2_remaining_kg=mass_flow(n2_remaining,28)
h2_remaining_kg=mass_flow(h2_remaining,2)
nh3_generated_kg=mass_flow(nh3_generated,17)
total_inlet=Total_feed
total_impurities= Total_feed -Total_pure_feed
total_outlet=n2_remaining_kg+h2_remaining_kg +nh3_generated_kg +total_impurities
mass_balance_error=total_inlet-total_outlet

print("feed information")
print("Total inlet  is ", total_inlet,"kg/h")
print("Total pure feed is",Total_pure_feed, "kg/h")
print("Total impuritiies is",total_impurities,"kg/h")
print()
print("reaction results ")
print("limiting reactant is",limiting_reactant )
print("reactor conversion is",conversion,"%")
print("N2 consumed is",n2_consumed,"kmol/h")
print("H2 consumed is", h2_consumed,"kmol/h")
print("NH3 generated is ",nh3_generated_kg ,"kg/h")
print()
print("Outlet information")
print("N2 remaining is",n2_remaining_kg,"kg/h")
print("H2 remaining is ",h2_remaining_kg, "kg/h")
print("Total Outlet is ",total_outlet,"kg/h")
print()
print("Total inlet = Total outlet")
print("Mass balance error = Total inlet - Total outlet")
print()
print("mass balace error is ",mass_balance_error)
print()
def calc_conversion(consumed,supplied):      # renamed: it was overwriting the variable 'conversion'
    return (consumed/supplied)*100
n2conversion=calc_conversion(n2_consumed,molar_flows["Nitrogen"])
print('nitrogen conversion =' , n2conversion,"%")
h2conversion=calc_conversion(h2_consumed,molar_flows["Hydrogen"])
print('hydrogen conversion =' , h2conversion,"%")
theoritical_nh3=2*limiting_ratio*17
nh3_yield=nh3_generated_kg/theoritical_nh3*100      # kg compared with kg
print("Theoritical ammonia production =",theoritical_nh3,"kg/h")
print("the % yield of Ammonia is ",nh3_yield,"%")
nh3_recovery_efficiency=float(input("Enter NH3 recovery efficiency(%): "))
n2_recycle_fraction=float(input("enter N2 recycle fraction (%) :"))
h2_recycle_fraction= float(input("Enter H2 recycle fraction (%):"))

nh3_recovered=nh3_generated_kg*nh3_recovery_efficiency/100
n2recycled=n2_remaining_kg*n2_recycle_fraction/100
h2recycled=h2_remaining_kg*h2_recycle_fraction/100
def unrecycled( total_amount ,  recovered_amount):
     return total_amount-recovered_amount
nh3_unrecovered=unrecycled(nh3_generated_kg, nh3_recovered)
n2_unrecovered=unrecycled(n2_remaining_kg,n2recycled)
h2_unrecovered=unrecycled(h2_remaining_kg, h2recycled)
print("Ammonia recovered =",nh3_recovered,"kg/h")
print("Ammonia lost =", nh3_unrecovered ,"kg/h")
print("Nitrogen recycled =", n2recycled ,"kg/h")
print("Nitrogen unrecycled =", n2_unrecovered,"kg/h")
print("Hydrogen recycled =", h2recycled,"kg/h")
print("Hydrogen UNrecycled =", h2_unrecovered,"kg/h")
purge_fraction =float(input("Enter the purge percentage (%) :"))
n2_purged= n2recycled*purge_fraction /100       # purge is taken from the recycle stream
h2_purged = h2recycled*purge_fraction/100

n2_recycled=n2recycled-n2_purged
h2_recycled=h2recycled-h2_purged
print("Nitrogen purged",n2_purged,"kg/h")
print("Hydrogen purged =",h2_purged,"kg/h")
print("Nitrogen recycled=",n2_recycled,"kg/h")
print("Hydrogen recycled =",h2_recycled,"kg/h")


# C. RECYCLE INTEGRATION INTO REACTOR
# The recycle is repeated until the recycle stream stops changing (steady state).
# Everything above this line is the single-pass (first pass) calculation.

print()
print("RECYCLE INTEGRATION")

tolerance = 1e-9
max_iterations = 1000
iteration = 0

while iteration < max_iterations:

    iteration = iteration + 1

    # Convert recycled mass flow into molar flow

    n2_recycled_kmol = n2_recycled / 28
    h2_recycled_kmol = h2_recycled / 2

    # Combine fresh feed and recycled feed

    n2_inlet = molar_flows["Nitrogen"] + n2_recycled_kmol
    h2_inlet = molar_flows["Hydrogen"] + h2_recycled_kmol

    # Identify limiting reactant again

    ratio_N2 = n2_inlet / 1
    ratio_H2 = h2_inlet / 3

    if ratio_N2 < ratio_H2:
        limiting_reactant = "Nitrogen"
        limiting_ratio = ratio_N2

    elif ratio_H2 < ratio_N2:
        limiting_reactant = "Hydrogen"
        limiting_ratio = ratio_H2

    else:
        limiting_reactant = "Both"
        limiting_ratio = ratio_N2

    # Recalculate reaction using combined feed
    reaction_extent = limiting_ratio * conversion / 100

    n2_consumed = reaction_extent
    h2_consumed = 3 * reaction_extent
    nh3_generated = 2 * reaction_extent

    # Calculate remaining reactants

    n2_remaining = n2_inlet - n2_consumed
    h2_remaining = h2_inlet - h2_consumed

    # Convert molar flow into mass flow

    n2_remaining_kg = mass_flow(n2_remaining, 28)
    h2_remaining_kg = mass_flow(h2_remaining, 2)
    nh3_generated_kg = mass_flow(nh3_generated, 17)

    # Separation, recycle and purge for this pass (same formulas as above)

    nh3_recovered = nh3_generated_kg * nh3_recovery_efficiency / 100
    n2recycled = n2_remaining_kg * n2_recycle_fraction / 100
    h2recycled = h2_remaining_kg * h2_recycle_fraction / 100

    nh3_unrecovered = unrecycled(nh3_generated_kg, nh3_recovered)
    n2_unrecovered = unrecycled(n2_remaining_kg, n2recycled)
    h2_unrecovered = unrecycled(h2_remaining_kg, h2recycled)

    n2_purged = n2recycled * purge_fraction / 100
    h2_purged = h2recycled * purge_fraction / 100

    n2_recycled_new = n2recycled - n2_purged
    h2_recycled_new = h2recycled - h2_purged

    # Check whether the recycle stream has stopped changing

    change = abs(n2_recycled_new - n2_recycled) + abs(h2_recycled_new - h2_recycled)

    n2_recycled = n2_recycled_new
    h2_recycled = h2_recycled_new

    if change < tolerance:
        break

if change < tolerance:
    print("Converged after", iteration, "iterations")
else:
    print("WARNING: recycle did not converge after", iteration, "iterations.")
    print("Unreacted gases cannot leave the plant (check purge and recycle fractions),")
    print("so they build up and no steady state exists. Results below are NOT valid.")

print("Total N2 entering reactor =", n2_inlet, "kmol/h")
print("Total H2 entering reactor =", h2_inlet, "kmol/h")
print("New limiting reactant =", limiting_reactant)

print()
print("--- RECYCLE ADJUSTED REACTOR RESULTS (STEADY STATE) ---")

print("N2 consumed =", n2_consumed, "kmol/h")
print("H2 consumed =", h2_consumed, "kmol/h")
print("NH3 generated =", nh3_generated_kg, "kg/h")

print("N2 remaining =", n2_remaining_kg, "kg/h")
print("H2 remaining =", h2_remaining_kg, "kg/h")

print()
print("--- STEADY STATE SEPARATION, RECYCLE AND PURGE ---")

print("Ammonia recovered =", nh3_recovered, "kg/h")
print("Ammonia lost =", nh3_unrecovered, "kg/h")
print("Nitrogen unrecycled =", n2_unrecovered, "kg/h")
print("Hydrogen unrecycled =", h2_unrecovered, "kg/h")
print("Nitrogen purged =", n2_purged, "kg/h")
print("Hydrogen purged =", h2_purged, "kg/h")
print("Nitrogen recycled =", n2_recycled, "kg/h")
print("Hydrogen recycled =", h2_recycled, "kg/h")


# D. OVERALL PLANT MASS BALANCE

print()
print("===== OVERALL PLANT MASS BALANCE =====")

# Total fresh material entering the plant
plant_inlet = Total_feed

# Calculate total impurities entering the plant
total_impurities = Total_feed - Total_pure_feed

# External material leaving the plant
total_product = nh3_recovered

total_purge = n2_purged + h2_purged

total_loss = nh3_unrecovered

# Unrecycled N2 and H2 also leave the plant
total_unrecycled = n2_unrecovered + h2_unrecovered

# At steady state the recycle stream stays inside the plant,
# so it is NOT counted as an outlet.
# Total plant outlet
plant_outlet = (
    total_product
    + total_purge
    + total_loss
    + total_unrecycled
    + total_impurities
)

# Calculate mass balance error
plant_mass_balance_error = plant_inlet - plant_outlet

# Calculate percentage error
if plant_inlet != 0:
    plant_error_percentage = (
        abs(plant_mass_balance_error) / plant_inlet
    ) * 100
else:
    plant_error_percentage = 0

# Display results

print("Total fresh plant inlet =", plant_inlet, "kg/h")
print("Ammonia recovered =", total_product, "kg/h")
print("Total purge =", total_purge, "kg/h")
print("Ammonia loss =", total_loss, "kg/h")
print("Unrecycled N2 + H2 =", total_unrecycled, "kg/h")
print("Total impurities =", total_impurities, "kg/h")

print("Total plant outlet =", plant_outlet, "kg/h")

print("Plant mass balance error =", plant_mass_balance_error, "kg/h")

print("Plant error percentage =", plant_error_percentage, "%")

if plant_error_percentage < 0.01:
    print("Plant mass balance: VALID")
    plant_status = "VALID"
else:
    print("Plant mass balance: CHECK REQUIRED")
    plant_status = "CHECK REQUIRED"

# ==========================================================
# 15. COMPONENT-WISE MASS BALANCE
# ==========================================================

print("\n===== COMPONENT-WISE MASS BALANCE =====")

# Nitrogen balance (kg/h)

nitrogen_in = n2_inlet * 28

nitrogen_in_ammonia = nh3_generated_kg * 14 / 17

nitrogen_out = n2_remaining_kg + nitrogen_in_ammonia

nitrogen_error = nitrogen_in - nitrogen_out


# Hydrogen balance (kg/h)

hydrogen_in = h2_inlet * 2

hydrogen_in_ammonia = nh3_generated_kg * 3 / 17

hydrogen_out = h2_remaining_kg + hydrogen_in_ammonia

hydrogen_error = hydrogen_in - hydrogen_out


# Impurity balance (kg/h)

impurity_in = total_impurities

impurity_out = total_impurities

impurity_error = impurity_in - impurity_out


# Display component balances

print("\nNitrogen input =", nitrogen_in, "kg/h")
print("Nitrogen output =", nitrogen_out, "kg/h")
print("Nitrogen error =", nitrogen_error, "kg/h")

print("\nHydrogen input =", hydrogen_in, "kg/h")
print("Hydrogen output =", hydrogen_out, "kg/h")
print("Hydrogen error =", hydrogen_error, "kg/h")

print("\nImpurity input =", impurity_in, "kg/h")
print("Impurity output =", impurity_out, "kg/h")
print("Impurity error =", impurity_error, "kg/h")

# Overall plant component balance: fresh N and H atoms in, N and H leaving the plant

fresh_n_in = molar_flows["Nitrogen"] * 28
fresh_h_in = molar_flows["Hydrogen"] * 2

n_out_plant = (n2_purged + n2_unrecovered) + nh3_recovered * 14 / 17 + nh3_unrecovered * 14 / 17
h_out_plant = (h2_purged + h2_unrecovered) + nh3_recovered * 3 / 17 + nh3_unrecovered * 3 / 17

print("\nFresh nitrogen in =", fresh_n_in, "kg/h")
print("Nitrogen leaving plant =", n_out_plant, "kg/h")
print("Plant nitrogen error =", fresh_n_in - n_out_plant, "kg/h")

print("\nFresh hydrogen in =", fresh_h_in, "kg/h")
print("Hydrogen leaving plant =", h_out_plant, "kg/h")
print("Plant hydrogen error =", fresh_h_in - h_out_plant, "kg/h")

if (abs(nitrogen_error) < 0.01 and abs(hydrogen_error) < 0.01
        and abs(impurity_error) < 0.01
        and abs(fresh_n_in - n_out_plant) < 0.01
        and abs(fresh_h_in - h_out_plant) < 0.01):
    component_status = "VALID"
else:
    component_status = "CHECK REQUIRED"

# ==========================================================
# 17. INDUSTRIAL PERFORMANCE REPORT
# ==========================================================

print("\n")
print("=" * 55)
print("       INDUSTRIAL AMMONIA PLANT REPORT")
print("=" * 55)


# Reactor performance

n2_conversion = (n2_consumed / n2_inlet) * 100

h2_conversion = (h2_consumed / h2_inlet) * 100


# Theoretical production

theoretical_nh3 = limiting_ratio * 2 * 17


# Actual ammonia yield

if theoretical_nh3 > 0:

    ammonia_yield = (
        nh3_generated_kg / theoretical_nh3
    ) * 100

else:

    ammonia_yield = 0


# Recovery performance
# (consistent now: recovered and generated are from the same steady state)

if nh3_generated_kg > 0:

    recovery_performance = (
        nh3_recovered / nh3_generated_kg
    ) * 100

else:

    recovery_performance = 0


# Recycle performance

total_recycle = n2_recycled + h2_recycled

if Total_pure_feed > 0:

    recycle_ratio = (
        total_recycle / Total_pure_feed
    ) * 100

else:

    recycle_ratio = 0


# Performance report

print("\n--- FEED INFORMATION ---")

print("Total fresh feed:", Total_feed, "kg/h")

print("Pure feed:", Total_pure_feed, "kg/h")

print("Total impurities:", total_impurities, "kg/h")


print("\n--- REACTOR PERFORMANCE ---")

print("Limiting reactant:", limiting_reactant)

print("Nitrogen conversion:", n2_conversion, "%")

print("Hydrogen conversion:", h2_conversion, "%")

print("Theoretical NH3:", theoretical_nh3, "kg/h")

print("Actual NH3 production:", nh3_generated_kg, "kg/h")

print("Ammonia yield:", ammonia_yield, "%")


print("\n--- PRODUCT PERFORMANCE ---")

print("Ammonia recovered:", nh3_recovered, "kg/h")

print("Ammonia unrecovered:", nh3_unrecovered, "kg/h")

print("Recovery performance:", recovery_performance, "%")


print("\n--- RECYCLE PERFORMANCE ---")

print("Nitrogen recycled:", n2_recycled, "kg/h")

print("Hydrogen recycled:", h2_recycled, "kg/h")

print("Total recycled:", total_recycle, "kg/h")

print("Recycle ratio:", recycle_ratio, "%")


print("\n--- PLANT PERFORMANCE ---")

print("Total plant inlet:", plant_inlet, "kg/h")

print("Total plant outlet:", plant_outlet, "kg/h")

print("Plant mass balance error:",
      plant_mass_balance_error, "kg/h")

print("Plant error percentage:",
      plant_error_percentage, "%")


print("\n--- FINAL STATUS ---")

print("Plant balance:", plant_status)

print("Component balance:", component_status)

print("=" * 55)

print("       END OF INDUSTRIAL REPORT")

print("=" * 55)

# ==========================================================
# 18. INPUT VALIDATION AND ERROR HANDLING
# ==========================================================

def get_positive_float(message):

    while True:

        try:

            value = float(input(message))

            if value <= 0:

                print("Enter a value greater than zero.")

            else:

                return value

        except ValueError:

            print("Invalid input. Enter a number.")


def get_percentage(message):

    while True:

        try:

            value = float(input(message))

            if 0 <= value <= 100:

                return value

            else:

                print("Percentage must be between 0 and 100.")

        except ValueError:

            print("Invalid percentage.")


def get_material_name():

    while True:

        material = input(
            "Enter material name (Nitrogen/Hydrogen): "
        ).strip().title()

        if material in ["Nitrogen", "Hydrogen"]:

            return material

        print("Invalid material name.")


# Use these functions in your existing input section:
#
# material = get_material_name()
# Flow_rate = get_positive_float("Enter flow rate: ")
# purity = get_percentage("Enter purity: ")
#
# conversion = get_percentage("Enter conversion: ")
# nh3_recovery_efficiency = get_percentage(
#     "Enter ammonia recovery efficiency: "
# )