import pydot
from docx import Document
from docx.shared import Inches

def create_erd():
    graph = pydot.Dot(graph_type='graph', rankdir='LR')

    # Entities (Rectangles)
    entities = {
        'User': pydot.Node('User', shape='rectangle', label='User'),
        'PasswordEntry': pydot.Node('PasswordEntry', shape='rectangle', label='PasswordEntry'),
        'SecurityQuestion': pydot.Node('SecurityQuestion', shape='rectangle', label='SecurityQuestion'),
        'UserSecurityAnswer': pydot.Node('UserSecurityAnswer', shape='rectangle', label='UserSecurityAnswer')
    }
    for e in entities.values():
        graph.add_node(e)

    # Attributes (Ovals)
    attributes = {
        'User': ['id (PK)', 'name', 'phone', 'username', 'email', 'masterPassword', 'twoFactorEnabled', 'otpCode', 'otpExpiry'],
        'PasswordEntry': ['id (PK)', 'accountName', 'website', 'username', 'encryptedPassword', 'category', 'notes', 'createdAt', 'favorite'],
        'SecurityQuestion': ['id (PK)', 'questionText'],
        'UserSecurityAnswer': ['id (PK)', 'answerHash']
    }

    for entity, attrs in attributes.items():
        for attr in attrs:
            attr_node = pydot.Node(f'{entity}_{attr}', shape='ellipse', label=attr)
            graph.add_node(attr_node)
            graph.add_edge(pydot.Edge(entities[entity], attr_node))

    # Relationships (Diamonds)
    relationships = {
        'Owns': pydot.Node('Owns', shape='diamond', label='Owns'),
        'Answers': pydot.Node('Answers', shape='diamond', label='Answers'),
        'RefersTo': pydot.Node('RefersTo', shape='diamond', label='Refers To')
    }
    for r in relationships.values():
        graph.add_node(r)

    # Connect Entities through Relationships
    # User owns PasswordEntry (1:N)
    graph.add_edge(pydot.Edge(entities['User'], relationships['Owns'], label='1'))
    graph.add_edge(pydot.Edge(relationships['Owns'], entities['PasswordEntry'], label='N'))

    # User answers SecurityQuestion via UserSecurityAnswer (1:N)
    graph.add_edge(pydot.Edge(entities['User'], relationships['Answers'], label='1'))
    graph.add_edge(pydot.Edge(relationships['Answers'], entities['UserSecurityAnswer'], label='N'))

    # UserSecurityAnswer refers to SecurityQuestion (N:1)
    graph.add_edge(pydot.Edge(entities['UserSecurityAnswer'], relationships['RefersTo'], label='N'))
    graph.add_edge(pydot.Edge(relationships['RefersTo'], entities['SecurityQuestion'], label='1'))

    return graph

if __name__ == '__main__':
    try:
        graph = create_erd()
        graph.write_png('erd_diagram.png')
        
        doc = Document()
        doc.add_heading('Password Manager ERD', 0)
        doc.add_picture('erd_diagram.png', width=Inches(6.0))
        doc.save('C:/Users/Lenovo/Downloads/passwordmanager_upgraded/passwordmanager/ERD_Diagram.docx')
        print("Success")
    except Exception as e:
        print(f"Error: {e}")
