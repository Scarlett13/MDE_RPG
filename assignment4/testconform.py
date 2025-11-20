from metamodel import mm_cs
from runtime_mm import runtime_mm
from runtime_model import runtime_model
from model import conforming_model
from state.devstate import DevState
from bootstrap.scd import bootstrap_scd
from concrete_syntax.textual_od import parser
from framework.conformance import Conformance, render_conformance_check_result
from concrete_syntax.plantuml import renderer as plantuml
from concrete_syntax.plantuml.make_url import make_url

state = DevState()
print('\n')
print("Load SCD")
mmm = bootstrap_scd(state)
print("Done")

print("Parsing MM")
mm = parser.parse_od(state, m_text=mm_cs+runtime_mm, mm=mmm)
print("Done")

### for conforming model
print('\n\n')
print("Parsing Conforming Model")
cm = parser.parse_od(state, m_text=conforming_model+runtime_model, mm=mm)
print("Done")

print("Valid?")
conf_cm = Conformance(state, cm, mm)
print(render_conformance_check_result(conf_cm.check_nominal()))

print("Conforming Model Visualization\n")
conforming_uml = plantuml.render_package("Assignment 2", plantuml.render_class_diagram(state, mm))
conforming_uml += plantuml.render_package("Conforming Model", plantuml.render_object_diagram(state, cm, mm)) 
conforming_uml += plantuml.render_trace_conformance(state, cm, mm)
print(make_url(conforming_uml))
