import bpy


class OBJECT_OT_collide_spheres(bpy.types.Operator):
    """Collide the two selected spheres"""  # Shown as the button tooltip
    bl_idname = "object.collide_spheres"
    bl_label = "Collide Spheres"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        # TODO: check that exactly two spheres are selected
        return {'FINISHED'}


def menu_func(self, context):
    self.layout.operator(OBJECT_OT_collide_spheres.bl_idname)


def register():
    bpy.utils.register_class(OBJECT_OT_collide_spheres)
    bpy.types.VIEW3D_MT_object.append(menu_func)


def unregister():
    bpy.types.VIEW3D_MT_object.remove(menu_func)
    bpy.utils.unregister_class(OBJECT_OT_collide_spheres)