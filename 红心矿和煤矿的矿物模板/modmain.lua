GLOBAL.setmetatable(env,{__index=function(t,k) return GLOBAL.rawget(GLOBAL,k) end})	

PrefabFiles = 
{
	"redheart", --redheart
	"rock_redheart",
	"redheart_salve",
	"redheart_star",
	"redheart_really",

	"coals", --coal
	"rock_coal",
	"coals_stone",
	

}

Assets = {

	Asset("ATLAS", "images/inventoryimages/redheart.xml"), --redheart
    Asset("IMAGE", "images/inventoryimages/redheart.tex"),	

	Asset("ATLAS", "images/inventoryimages/rock_redheart.xml"),
    Asset("IMAGE", "images/inventoryimages/rock_redheart.tex"),

	Asset("ATLAS", "images/inventoryimages/redheart_salve.xml"),
    Asset("IMAGE", "images/inventoryimages/redheart_salve.tex"),

	Asset("ATLAS", "images/inventoryimages/redheart_star.xml"),
    Asset("IMAGE", "images/inventoryimages/redheart_star.tex"),

	Asset("ATLAS", "images/inventoryimages/redheart_really.xml"),
    Asset("IMAGE", "images/inventoryimages/redheart_really.tex"),


	Asset("ATLAS", "images/inventoryimages/coals.xml"), --coal
    Asset("IMAGE", "images/inventoryimages/coals.tex"),

	Asset("ATLAS", "images/inventoryimages/rock_coal.xml"),
    Asset("IMAGE", "images/inventoryimages/rock_coal.tex"),

	Asset("ATLAS", "images/inventoryimages/coals_stone.xml"),
    Asset("IMAGE", "images/inventoryimages/coals_stone.tex"),
	
}

AddMinimapAtlas("images/inventoryimages/rock_redheart.xml") --redheart
AddMinimapAtlas("images/inventoryimages/redheart.xml")
AddMinimapAtlas("images/inventoryimages/redheart_salve.xml")
AddMinimapAtlas("images/inventoryimages/redheart_star.xml")
AddMinimapAtlas("images/inventoryimages/redheart_really.xml")

AddMinimapAtlas("images/inventoryimages/coals.xml") --coal
AddMinimapAtlas("images/inventoryimages/rock_coal.xml")
AddMinimapAtlas("images/inventoryimages/coals_stone.xml")

local require = GLOBAL.require
local STRINGS = GLOBAL.STRINGS
local Ingredient = GLOBAL.Ingredient
local RECIPETABS = GLOBAL.RECIPETABS
local TECH = GLOBAL.TECH 


STRINGS.NAMES.ROCK_REDHEART = "红心矿" --redheart
STRINGS.CHARACTERS.GENERIC.DESCRIBE.ROCK_REDHEART = " 沾满鲜血，难以想象它的过去.."

STRINGS.NAMES.REDHEART = "红心石"
STRINGS.CHARACTERS.GENERIC.DESCRIBE.REDHEART = " 红心矿的产物，它好像活的生命！"

STRINGS.NAMES.REDHEART_SALVE = "红心血膏"
STRINGS.CHARACTERS.GENERIC.DESCRIBE.REDHEART_SALVE = " 它可以治愈我的生命让我充满活力！"
STRINGS.RECIPE_DESC.REDHEART_SALVE = "治疗药膏的升级版" 

STRINGS.NAMES.REDHEART_STAR = "血红心星"
STRINGS.CHARACTERS.GENERIC.DESCRIBE.REDHEART_STAR = " 可以汲取别人鲜血的锤子。"
STRINGS.RECIPE_DESC.REDHEART_STAR = "可以汲取别人的鲜血，但会丢失一点代价。" 

STRINGS.NAMES.REDHEART_REALLY = "真正的红心"
STRINGS.CHARACTERS.GENERIC.DESCRIBE.REDHEART_REALLY = " 鲜活的心脏。"
STRINGS.RECIPE_DESC.REDHEART_REALLY = "活着的矿石。" 


STRINGS.NAMES.COALS = "煤矿石" --coal
STRINGS.CHARACTERS.GENERIC.DESCRIBE.COALS = " 顶级的燃料。"

STRINGS.NAMES.ROCK_COAL = "自然生成的煤矿石"
STRINGS.CHARACTERS.GENERIC.DESCRIBE.ROCK_COAL = " 我要挖煤致富啦。"

STRINGS.NAMES.COALS_STONE = "煤块"
STRINGS.CHARACTERS.GENERIC.DESCRIBE.COALS_STONE = " 煤矿的高压缩形态。"
STRINGS.RECIPE_DESC.COALS_STONE = "将煤矿石凝聚在一起。" 




AddRecipe("redheart_salve",{
	Ingredient("redheart", 2, "images/inventoryimages/redheart.xml"),
	Ingredient("healingsalve", 1),
	},RECIPETABS.REFINE, TECH.SCIENCE_ONE, nil, nil, nil, nil ,nil, "images/inventoryimages/redheart_salve.xml", "redheart_salve.tex")

AddRecipe("redheart_star",{
	Ingredient("redheart", 25, "images/inventoryimages/redheart.xml"),              
	Ingredient("nightstick", 1),
	},RECIPETABS.WAR, TECH.SCIENCE_TWO, nil, nil, nil, nil ,nil, "images/inventoryimages/redheart_star.xml", "redheart_star.tex")

AddRecipe("coals_stone",{
	Ingredient("coals", 9, "images/inventoryimages/coals.xml"),              
	},RECIPETABS.REFINE, TECH.SCIENCE_ONE, nil, nil, nil, nil ,nil, "images/inventoryimages/coals_stone.xml", "coals_stone.tex")

AddRecipe("redheart_really",{
	Ingredient(CHARACTER_INGREDIENT.HEALTH, 100),    
	Ingredient("redheart", 10, "images/inventoryimages/redheart.xml"),    
	Ingredient("redheart_salve", 1, "images/inventoryimages/redheart_salve.xml"),         
	},RECIPETABS.REFINE, TECH.NONE, nil, nil, nil, nil ,nil, "images/inventoryimages/redheart_really.xml", "redheart_really.tex")

AddRecipe("shadowheart",{
	Ingredient("coals_stone", 20, "images/inventoryimages/coals_stone.xml"),    
	Ingredient("redheart_really", 1, "images/inventoryimages/redheart_really.xml"),    
	Ingredient(CHARACTER_INGREDIENT.HEALTH, 10),   
	},RECIPETABS.REFINE, TECH.SCIENCE_TWO)

AddRecipe("livinglog",{
    Ingredient("redheart", 5, "images/inventoryimages/redheart.xml"),      
    Ingredient("log", 3),    
	Ingredient(CHARACTER_INGREDIENT.HEALTH, 5),         
	},RECIPETABS.REFINE, TECH.SCIENCE_ONE)

AddRecipe("redgem",{
	Ingredient("redheart", 2, "images/inventoryimages/redheart.xml"),      
	Ingredient("rocks", 2, "images/inventoryimages/redheart_really.xml"),           
	},RECIPETABS.REFINE, TECH.ONE)

AddRecipe("purplegem",{
	Ingredient("redheart", 3, "images/inventoryimages/redheart.xml"),      
	Ingredient("bluegem", 1),    
	Ingredient(CHARACTER_INGREDIENT.HEALTH, 20),         
	},RECIPETABS.REFINE, TECH.SCIENCE_ONE)

AddRecipe("spider_healer_item",{
	Ingredient("redheart", 2, "images/inventoryimages/redheart.xml"),       
	Ingredient("orangegem", 1),    
	Ingredient(CHARACTER_INGREDIENT.HEALTH, 5),         
	},RECIPETABS.REFINE, TECH.SCIENCE_ONE, nil, nil, nil, 5)
                 
AddRecipe("nightmarefuel",{
	Ingredient("coals_stone", 1, "images/inventoryimages/coals_stone.xml"),            
	Ingredient("petals_evil", 2),    
	Ingredient(CHARACTER_INGREDIENT.SANITY, 5), 
	},RECIPETABS.REFINE, TECH.SCIENCE_ONE, nil, nil, nil, 3)

AddRecipe("horrorfuel",{
	Ingredient("redheart", 6, "images/inventoryimages/redheart.xml"),            
	Ingredient("nightmarefuel", 2),    
	Ingredient(CHARACTER_INGREDIENT.SANITY, 5), 
	},RECIPETABS.REFINE, TECH.SCIENCE_TWO, nil, nil, nil, 2)

AddRecipe("dreadstone",{
	Ingredient("redheart", 6, "images/inventoryimages/redheart.xml"),            
	Ingredient("horrorfuel", 1),    
	Ingredient(CHARACTER_INGREDIENT.SANITY, 5), 
	},RECIPETABS.REFINE, TECH.SCIENCE_TWO)

AddRecipe("beardhair",{
	Ingredient("coals", 3, "images/inventoryimages/coals.xml"),            
	Ingredient("beefalowool", 1),    
	Ingredient(CHARACTER_INGREDIENT.SANITY, 5), 
	},RECIPETABS.REFINE, TECH.SCIENCE_TWO)

	