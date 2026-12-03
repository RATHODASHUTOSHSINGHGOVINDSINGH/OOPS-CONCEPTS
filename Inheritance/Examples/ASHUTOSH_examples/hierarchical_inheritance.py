class UserRole:
    def access_dashboard(self):
        print("Accessing central dashboard...")

class EditorRole(UserRole):
    def edit_post(self):
        print("Editing blog post...")

class ViewerRole(UserRole):
    def view_post(self):
        print("Viewing blog post...")

# Demonstration
 
editor = EditorRole()
viewer = ViewerRole()

editor.access_dashboard()  # Shared Parent Behavior
editor.edit_post()

viewer.access_dashboard()  # Shared Parent Behavior
viewer.view_post()