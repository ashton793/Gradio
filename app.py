import gradio as gr
gr.close_all()

def getDetails(name, age, preference, hobbies):
  return f"Name: (name}\nAge: (age)\nSubject Preference: (preference)\n Hobbies: ([h for h in hobbies])"

demo gr. Interface(
  fn-getDetails,
  inputs [gr. Textbox(label="Name: "), 9
     gr.Slider (label="Age: "), 10
     gr.Radio(label="Subject Preference:", choices=['C', 'C#', 'Java', 'Python']), 11
     gr. Checkboxgroup(label='Hobbies:', choices['Painting', 'Singing', 'Reading', 'Gaming'])
  ],
  outputs [gr.Textbox()]
)
demo.launch()
