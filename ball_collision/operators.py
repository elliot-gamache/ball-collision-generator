import bpy


class OBJECT_OT_collide_spheres(bpy.types.Operator):
    """Collide the two selected spheres"""  # Shown as the button tooltip
    bl_idname = "object.collide_spheres"
    bl_label = "Collide Spheres"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        # TODO: check that exactly two spheres are selected
        return {'FINISHED'}

def register():
    bpy.utils.register_class(OBJECT_OT_collide_spheres)

def unregister():
    bpy.utils.unregister_class(OBJECT_OT_collide_spheres)
