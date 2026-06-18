from integration.system_integration import integrate_system

def test_integration():
    assert integrate_system() == 'System Integrated Successfully'
