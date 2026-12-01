
import gradio as gr

def greet(crop, water):
    return f"Selected Crop: {crop}\nWater Quantity: {water} Liters"

demo = gr.Interface(
    fn=greet,
    inputs=[
        gr.Dropdown(
            ["Wheat", "Rice", "Cotton", "Sugarcane", "Maize"],
            label="Select Your Crop"
        ),
        gr.Slider(0, 1000, value=500, label="Water Quantity")
    ],
    outputs="text",
    title="Smart Crop Watering System",
    description="Welcome to Smart Agriculture Dashboard"
)

demo.launch()
