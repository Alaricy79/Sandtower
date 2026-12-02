from crane import crane
from pprint import pprint

# print("Файл успешно найден:", crane.__file__)
# print("Доступные объекты внутри:", [x for x in dir(crane) if not x.startswith("__")])

#pprint(crane.crane_data.result_data)
for item in crane.crane_ptah_template_dataset:
    print(item.name)

input_data = {
        'climate': 'У1',
        'temp_min': -20,
        'temp_max': 40,
        'crane_way_length': 100,
        'crane_way_rail': 'Р-65',

        'cap': 30, 'aux_cap': None,
        'mod': 3,
        'span': 20,
        'height': 8, 'aux_height': None,
        'hoist_speed': None, 'aux_hoist_speed': None,
        'trolley_speed': None,
        'bridge_speed': None,

        'aux_mod': None,
        'bridge_mod': 3,
        'trolley_mod': 3,

        'std_hook': None,
        'aux_std_hook': None,
        'std_hoist_red': None,
        'aux_std_hoist_red': None,
        'std_hoist_brake': None,
        'std_rope': None,
        'aux_std_rope': None,
        'std_hoist_mot': None,
        'aux_std_hoist_mot': None,
        'gripperty': None,
        'aux_qnt_trolley_drive': None,
        'qnt_drums': None,
        'qnt_trolley_drive': None,
        'qnt_red': None,
        'aux_qnt_trolley_wheel': None,
        'qnt_mot': None,
        'aux_gripperty': None,
        'aux_qnt_mot': None,
        'is_aux_trolley': None,
        'qnt_bridge_wheel': None,
        'std_bridge_red': None,
        'std_bridge_mot': None,
        'aux_qnt_red': None,
        'n_drum': None,
        'aux_trolley_speed': None,
        'qnt_trolley_wheel': None,
        'aux_qnt_brake': None,
        'qnt_brake': None,
        'aux_qnt_hooks': None,
        'aux_n_drum': None,
        'aux_qnt_drums': None,
        'drum_diam': None,
        'aux_std_hoist_brake': None,
        'qnt_bridge_drive': None,
        'aux_n_ropes': None,
        'trolley_rail': None,
        'qnt_hooks': None,
        'aux_trolley_mod': None,
        'n_ropes': None,
        'aux_drum_diam': None
        }

crane_data = crane.PP(crane.crane_ptah_template_dataset)
crane_data.fit(input_data)
crane_data.process()
if crane_data.result_data['aux_cap'] is None:
    crane_data.key_remoover('aux')
crane_data.remove_none()

pprint(crane_data.result_data)
print(len(input_data))
print(crane_data.max_level)