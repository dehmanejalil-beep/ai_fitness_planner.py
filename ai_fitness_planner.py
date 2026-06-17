import streamlit as st
import time

st.set_page_config(page_title="AI Fitness coach" , layout="centered")
st.title("AI coach")
st.write("let the ai design the perfect exercises and meals for you to reach your target")
st.write("---")

st.subheader("enter your physical data:")
col1 ,col2 = st.columns(2)

with col1 :
    current_weight = st.number_input(" current weight(kg):" , min_value=30.0 , max_value=200.0 , value=70.0 ,step=0.5)
    target_weight = st.number_input(" target weight(kg):" , min_value=30.0 , max_value=200.0 , value=70.0 ,step=0.5)
    
with col2 : 
    activity_level = st.selectbox("Current activity level: ",["idle(no exercises)","light activity(1-2 days)","averager activity(3-5 days)","high intense activity"])
    deit_performance = st.selectbox("Meal preferance:",["vegeterian","diverse protien","No seafood"])

st.write("")
if st.button("Generating a smart training and meal plan") :
    with st.spinner("AI now analyze your data and design the special plan...") :
        time.sleep(2.6)

        wieght_diff = target_weight - current_weight
        st.write("---")
        st.success("the smart plan was succesfully generated based on your target wieght ")
        st.header("FIrst!:open nutritional and macro plan")
        if wieght_diff > 0 :
            st.info(f"Bulking:your target is increase {wieght_diff:.2f}Kg of clear muscles .your body needs to a calories surplus  (preparing meals with high protein and carbs ) ")
            st.write("""
            * **breakfast** 4 eggs + 2 complete eggs + 80g oat with banana and milk.
            * **launch** 200g chiken breast + 150g wite rice + brokli with olive oil .
            * **snack before workout** 1 boiled sweet potato + a cup of black coffee
            * **dinner** 150g lean minced meat + boiled macaroni + green salade
            """)
        else :
            st.info("Cutting: your plan depends on  a light calories inabilty with increase the protien to save muscles")
            st.write("""
            * **breakfast** cottage cheese with tomatoes + 2 slices of brown toast + cucumber
            * **launch** 200g of grilled fish fillet + 150g brown rice + light gren salade
            * **dinner** acun of tuna without oil + greek salade with lemon
            """)
        st.write("---")

        st.header("Second!:Recommended exercise schedule")
        st.write(f"Here is a system for dividing exercises proportionally,({activity_level}) based on your choice of activity level.")

        if "average" in activity_level or "high" in activity_level : 
            st.write("""
                    * **Suggested exercise regimen:** push \ pull \ legs 
                    * **day 1 (push):** chest(bench press) + shoulders(front delt) + triceps(rear)
                    * **day 2 (pull):** back(pull ups) + biceps(curls) + bar padlling
                    * **day 3 (legs):** quads(squats) + hamstrings + front and rear legs flapping
                    * **day 4 (rest):** rest and recovery
                    """)
        else :
            st.write("""
                    * **Suggested exercise regimen:** full body workout
                    * **saturday, monday,wednesday:(Compound mechanical exercises) and for the rest of the week rest** 
                    """)
        st.caption("to reach your target always make sure to drink at least 3-4 letrs of water daily and increasa your wieghts")
        