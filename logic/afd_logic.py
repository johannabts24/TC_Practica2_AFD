import json
import xml.etree.ElementTree as ET
import math

class DFA:
    def __init__(self):
        self.states = []
        self.alphabet = []
        self.initial_state = None
        self.final_states = []
        self.transitions = {}

    def clear(self):
        self.__init__()

    def load_from_json(self, filepath):
        self.clear()
        with open(filepath, 'r') as f:
            data = json.load(f)
            self.states = data['states']
            self.alphabet = data['alphabet']
            self.initial_state = data['initial_state']
            self.final_states = data['final_states']
            self.transitions = {tuple(k.split(',')): v for k, v in data['transitions'].items()}

    def load_from_jff(self, filepath):
        self.clear()
        tree = ET.parse(filepath)
        root = tree.getroot()
        id_map = {}
        for s in root.findall('.//state'):
            name = s.get('name')
            id_map[s.get('id')] = name
            self.states.append(name)
            if s.find('initial') is not None: self.initial_state = name
            if s.find('final') is not None: self.final_states.append(name)
        for t in root.findall('.//transition'):
            f = id_map[t.find('from').text]
            to = id_map[t.find('to').text]
            r = t.find('read').text if t.find('read') is not None else "λ"
            self.transitions[(f, r)] = to
            if r != "λ" and r not in self.alphabet: self.alphabet.append(r)

    def validate_string(self, string):
        curr = self.initial_state
        path = [curr]
        if not curr: return False, path, "No inicial"
        for char in string:
            if (curr, char) in self.transitions:
                curr = self.transitions[(curr, char)]
                path.append(curr)
            else: return False, path, "Bloqueo"
        return curr in self.final_states, path, curr

    def draw_on_canvas(self, canvas):
        canvas.delete("all")
        canvas.update_idletasks()
        w, h = canvas.winfo_width(), canvas.winfo_height()
        cx, cy = w/2, h/2
        r, dist = 25, min(cx, cy) * 0.7
        pos = {s: (cx + dist*math.cos(2*math.pi*i/len(self.states)), 
                   cy + dist*math.sin(2*math.pi*i/len(self.states))) 
               for i, s in enumerate(self.states)}

        for (f, char), t in self.transitions.items():
            x1, y1 = pos[f]; x2, y2 = pos[t]
            color = "#38bdf8"
            if f == t:
                canvas.create_oval(x1-20, y1-50, x1+20, y1-10, outline=color)
                canvas.create_text(x1, y1-55, text=char, fill=color)
            else:
                canvas.create_line(x1, y1, x2, y2, arrow="last", fill="#94a3b8")
                canvas.create_text((x1+x2)/2, (y1+y2)/2 - 10, text=char, fill=color)

        for s in self.states:
            x, y = pos[s]
            col = "#fbbf24" if s == self.initial_state else "#38bdf8"
            canvas.create_oval(x-r, y-r, x+r, y+r, fill="#1e293b", outline=col, width=2)
            if s in self.final_states: canvas.create_oval(x-r+4, y-r+4, x+r-4, y+r-4, outline=col)
            canvas.create_text(x, y, text=s, fill="white")

    def save_to_json(self, path):
        """Guarda el AFD en un archivo JSON."""
        data = {
            "states": list(self.states),
            "alphabet": list(self.alphabet),
            "initial_state": self.initial_state,
            "final_states": list(self.final_states),
            "transitions": {f"{q},{a}": dest for (q, a), dest in self.transitions.items()}
        }
        with open(path, 'w') as f:
            json.dump(data, f, indent=4)

    def save_to_jff(self, path):
        """Guarda el AFD en formato .jff (XML) compatible con JFLAP."""
        import xml.etree.ElementTree as ET
        
        structure = ET.Element('structure')
        type_tag = ET.SubElement(structure, 'type')
        type_tag.text = 'fa'
        automaton = ET.SubElement(structure, 'automaton')

        # Diccionario para mapear nombres de estados a IDs numéricos (JFLAP usa IDs)
        state_to_id = {name: str(i) for i, name in enumerate(self.states)}

        # Crear estados
        for name in self.states:
            state_tag = ET.SubElement(automaton, 'state', id=state_to_id[name], name=name)
            # JFLAP necesita coordenadas, las ponemos por defecto o aleatorias
            ET.SubElement(state_tag, 'x').text = str(100.0 + 50 * int(state_to_id[name]))
            ET.SubElement(state_tag, 'y').text = str(100.0)
            
            if name == self.initial_state:
                ET.SubElement(state_tag, 'initial')
            if name in self.final_states:
                ET.SubElement(state_tag, 'final')

        # Crear transiciones
        for (src, char), dest in self.transitions.items():
            trans = ET.SubElement(automaton, 'transition')
            ET.SubElement(trans, 'from').text = state_to_id[src]
            ET.SubElement(trans, 'to').text = state_to_id[dest]
            ET.SubElement(trans, 'read').text = str(char)

        tree = ET.ElementTree(structure)
        tree.write(path, encoding='utf-8', xml_declaration=True)