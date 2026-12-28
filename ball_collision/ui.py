import bpy

from . import operators


def menu_func(self, context):
    self.layout.operator(operators.OBJECT_OT_collide_spheres.bl_idname)


def register():
    bpy.types.VIEW3D_MT_object.append(menu_func)


def unregister():
    bpy.types.VIEW3D_MT_object.remove(menu_func)
