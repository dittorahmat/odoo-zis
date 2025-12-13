# -*- coding: utf-8 -*-
from . import load_demo_data
from .load_demo_data import load_additional_demo_data

def post_init_hook(env):
    load_additional_demo_data(env)

