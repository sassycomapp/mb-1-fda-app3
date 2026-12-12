from ._anvil_designer import BaseLayoutTemplate
from anvil import *
import m3.components as m3
from routing import router


class BaseLayout(BaseLayoutTemplate):
  def __init__(self, **properties):
    super().__init__(**properties)
