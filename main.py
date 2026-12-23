from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label

Window.clearcolor = (0.07, 0.07, 0.07, 1)


class CalculatorApp(App):

  def build(self):
    self.expression = ""
    root = BoxLayout(orientation="vertical", padding=10, spacing=10)

    self.expr_label = Label(
        text="",
        font_size="22sp",
        color=(0.6, 0.6, 0.6, 1),
        size_hint=(1, 0.12),
        halign="right",
        valign="bottom",
    )
    self.expr_label.bind(size=self.expr_label.setter("text_size"))
    root.add_widget(self.expr_label)

    self.result_label = Label(
        text="0",
        font_size="48sp",
        bold=True,
        color=(1, 1, 1, 1),
        size_hint=(1, 0.18),
        halign="right",
        valign="middle",
    )
    self.result_label.bind(size=self.result_label.setter("text_size"))
    root.add_widget(self.result_label)

    grid = GridLayout(cols=4, spacing=8, size_hint=(1, 0.58))
    buttons = [
        ("C", (0.65, 0.65, 0.65, 1), (0, 0, 0, 1)),
        ("DEL", (0.65, 0.65, 0.65, 1), (0, 0, 0, 1)),
        ("%", (0.65, 0.65, 0.65, 1), (0, 0, 0, 1)),
        ("÷", (1, 0.62, 0.04, 1), (1, 1, 1, 1)),
        ("7", (0.2, 0.2, 0.2, 1), (1, 1, 1, 1)),
        ("8", (0.2, 0.2, 0.2, 1), (1, 1, 1, 1)),
        ("9", (0.2, 0.2, 0.2, 1), (1, 1, 1, 1)),
        ("×", (1, 0.62, 0.04, 1), (1, 1, 1, 1)),
        ("4", (0.2, 0.2, 0.2, 1), (1, 1, 1, 1)),
        ("5", (0.2, 0.2, 0.2, 1), (1, 1, 1, 1)),
        ("6", (0.2, 0.2, 0.2, 1), (1, 1, 1, 1)),
        ("-", (1, 0.62, 0.04, 1), (1, 1, 1, 1)),
        ("1", (0.2, 0.2, 0.2, 1), (1, 1, 1, 1)),
        ("2", (0.2, 0.2, 0.2, 1), (1, 1, 1, 1)),
        ("3", (0.2, 0.2, 0.2, 1), (1, 1, 1, 1)),
        ("+", (1, 0.62, 0.04, 1), (1, 1, 1, 1)),
        ("(", (0.14, 0.14, 0.14, 1), (1, 1, 1, 1)),
        ("0", (0.2, 0.2, 0.2, 1), (1, 1, 1, 1)),
        (")", (0.14, 0.14, 0.14, 1), (1, 1, 1, 1)),
        (".", (0.2, 0.2, 0.2, 1), (1, 1, 1, 1)),
    ]

    for text, bg, fg in buttons:
      btn = Button(
          text=text,
          font_size="24sp",
          bold=True,
          background_normal="",
          background_color=bg,
          color=fg,
          on_press=self.on_press,
      )
      grid.add_widget(btn)

    root.add_widget(grid)

    eq_btn = Button(
        text="=",
        font_size="30sp",
        bold=True,
        background_normal="",
        background_color=(1, 0.62, 0.04, 1),
        color=(1, 1, 1, 1),
        size_hint=(1, 0.12),
        on_press=self.calculate,
    )
    root.add_widget(eq_btn)
    return root

  def on_press(self, instance):
    char = instance.text
    if char == "C":
      self.expression = ""
      self.expr_label.text = ""
      self.result_label.text = "0"
    elif char == "DEL":
      self.expression = self.expression[:-1]
      self.result_label.text = self.expression if self.expression else "0"
    else:
      self.expression += char
      self.result_label.text = self.expression

  def calculate(self, instance):
    if not self.expression:
      return
    try:
      expr = (
          self.expression.replace("×", "*")
          .replace("÷", "/")
          .replace("%", "/100")
      )
      result = eval(expr, {"__builtins__": {}}, {})
      if isinstance(result, float) and result.is_integer():
        result = int(result)
      elif isinstance(result, float):
        result = round(result, 8)
      self.expr_label.text = f"{self.expression} ="
      self.result_label.text = str(result)
      self.expression = str(result)
    except ZeroDivisionError:
      self.result_label.text = "Div by 0"
      self.expression = ""
    except Exception:
      self.result_label.text = "Error"
      self.expression = ""


if __name__ == "__main__":
  CalculatorApp().run()
