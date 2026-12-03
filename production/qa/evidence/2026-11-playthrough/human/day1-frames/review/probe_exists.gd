extends SceneTree
## Throwaway read-only probe: compares ResourceLoader.exists, FileAccess.file_exists and load()
## for the art paths the release build warned about, run from the project folder (editor-side
## resource resolution, not the export). Prints one line per path and quits.

const PATHS := [
	"res://assets/production_art/characters/player/kaelen_topdown_alpha_sheet.png",
	"res://assets/generated_v2/sprites/player/kaelen_topdown_v2_alpha_sheet.png",
	"res://assets/generated_v2/sprites/enemies/fracture_slime_v2_alpha_sheet.png",
	"res://assets/generated_v2/sprites/player/kaelen_combat_v2_alpha_sheet.png",
	"res://assets/generated_v2/sprites/npcs/elara_v2_alpha_sheet.png",
	"res://assets/production_art/tilesets/oakhaven/oakhaven_afternoon_tileset.png",
	"res://assets/generated_v2/tilesets/oakhaven_v2_prototype_tileset.png",
	"res://assets/generated_v3/props/phase10mm_environment_prop_atlas.png",
	"res://assets/generated_v3/overlays/phase10mm_environment_decal_atlas.png",
	"res://assets/production_art/tilesets/ironhold/ironhold_tileset.png",
	"res://assets/production_art/tilesets/fractured_wastes/fractured_wastes_tileset.png",
	# Controls: present in the project with a .import file.
	"res://icon.svg",
	"res://assets/art_sources/backgrounds/environment_decal_atlas/environment_decal_atlas_contract_template.png",
]

func _initialize() -> void:
	for p in PATHS:
		var rl := ResourceLoader.exists(p)
		var fa := FileAccess.file_exists(p)
		var imp := FileAccess.file_exists(p + ".import")
		var loaded := "skip"
		if rl:
			var r = load(p)
			loaded = "ok:%s" % r.get_class() if r else "null"
		print("PROBE rl=%s fa=%s import=%s load=%s %s" % [rl, fa, imp, loaded, p])
	quit(0)
