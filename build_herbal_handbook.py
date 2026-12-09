import os
import math
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.utils import simpleSplit

os.makedirs("output", exist_ok=True)

PLUM_DARK = colors.Color(51/255, 32/255, 46/255)
PLUM_MID = colors.Color(78/255, 50/255, 70/255)
GOLD_BRIGHT = colors.Color(214/255, 178/255, 108/255)
GOLD_SOFT = colors.Color(186/255, 152/255, 88/255)
SAGE_DARK = colors.Color(44/255, 74/255, 54/255)
SAGE_LIGHT = colors.Color(227/255, 236/255, 229/255)
SAGE_HEADER = colors.Color(207/255, 222/255, 211/255)
INK = colors.Color(30/255, 32/255, 34/255)
MUTED = colors.Color(92/255, 96/255, 100/255)
BORDER_GRAY = colors.Color(188/255, 196/255, 190/255)

CATEGORIES = [
    ("GROUP 01", "BRAIN, MOOD & SLEEP", "herbal_infusion", [
        ("Chamomile & Lemon Balm Calm Tea", "infusion", "Gentle evening infusion formulated to quiet racing thoughts and ease nervous tension before rest.",
         "1 tbsp dried chamomile flowers; 1 tbsp dried lemon balm leaf; 1 cup (240 ml) boiling water; 1 tsp raw honey.",
         "Drink 1 warm cup 30 to 45 minutes before bedtime.", "Best consumed fresh; store leftover tea refrigerated up to 24 hours.",
         "1. Place chamomile and lemon balm into a warmed ceramic mug or teapot.\n2. Pour freshly boiled water over the herbs and cover tightly to retain volatile oils.\n3. Steep for 10 to 12 minutes, strain, and stir in raw honey.",
         "Avoid if allergic to plants in the Asteraceae (ragweed) family."),
        ("Passionflower & Skullcap Night Tincture", "tincture", "Concentrated hydro-alcoholic extract used traditionally to unwind mental restlessness and support deep sleep.",
         "1 oz (30 g) dried passionflower herb; 1 oz (30 g) dried skullcap; 8 oz (240 ml) 40% vodka or glycerin.",
         "Take 30 to 45 drops in a splash of water 30 minutes before sleep.", "Store in an amber dropper bottle away from sunlight for up to 3 years.",
         "1. Pack dried herbs loosely into a clean glass pint jar.\n2. Pour menstruum completely over herbs, leaving 1 inch of headspace, and seal.\n3. Shake daily for 4 weeks, strain through cheesecloth, and bottle.",
         "Do not combine with prescription sedatives without professional guidance."),
        ("Lavender & Oatstraw Nervous System Elixir", "elixir", "Nourishing mineral-rich tonic that blends soothing floral aromatics with restorative milky oat tops.",
         "2 tbsp milky oat tops; 1 tsp culinary lavender buds; 1 cup (240 ml) hot water; 2 tbsp raw honey.",
         "Sip 1/2 cup twice daily during periods of mental fatigue.", "Keep refrigerated in a sealed glass jar for up to 5 days.",
         "1. Steep oat tops and lavender in covered hot water for 20 minutes.\n2. Strain firmly through fine mesh to extract milky oat nutrients.\n3. Whisk in raw honey while warm and bottle.",
         "Safe for regular daytime use; non-drowsy in standard culinary amounts."),
        ("Valerian & Hops Deep Rest Decoction", "decoction", "Earthy root and strobile preparation tailored for occasional sleeplessness and physical restlessness.",
         "1 tsp dried valerian root; 1/2 tsp dried hops strobiles; 1/2 tsp fennel seed; 1.5 cups (360 ml) water.",
         "Take 1/2 cup 45 minutes prior to sleep as needed.", "Refrigerate in a covered jar and use within 48 hours.",
         "1. Simmer valerian root and fennel seeds gently in covered water for 10 minutes.\n2. Remove from heat, add hops strobiles, and steep covered for 5 minutes.\n3. Strain well and drink warm.",
         "Valerian may cause vivid dreams or morning grogginess in sensitive individuals.")
    ]),
    ("GROUP 02", "IMMUNE, SEASONAL & ALLERGY", "herbal_syrup", [
        ("Elderberry & Cinnamon Immune Syrup", "syrup", "Rich dark berry syrup fortified with warming spices to support seasonal resilience and throat comfort.",
         "1 cup (100 g) dried black elderberries; 2 cinnamon sticks; 1 tbsp fresh ginger; 3 cups water; 3/4 cup raw honey.",
         "Take 1 tbsp daily for maintenance, or every 3 hours during seasonal shifts.", "Store refrigerated in a sterilized glass bottle for up to 2 months.",
         "1. Simmer elderberries, cinnamon, and ginger in water uncovered until reduced by half.\n2. Cool to lukewarm, mash berries, and strain through fine muslin.\n3. Whisk raw honey into warm liquid until smooth and bottle.",
         "Never give raw honey preparations to infants under 12 months of age."),
        ("Echinacea & Astragalus Root Tincture", "tincture", "Dual-root extract designed to fortify baseline immune defenses across autumn and winter months.",
         "1.5 oz (42 g) dried echinacea root; 1.5 oz (42 g) sliced astragalus root; 10 oz (300 ml) 50% alcohol.",
         "Take 40 drops in warm water twice daily for up to 3 weeks.", "Keeps stable in a dark glass dropper bottle for 3 to 5 years.",
         "1. Combine chopped roots in a clean glass jar and cover fully with alcohol.\n2. Seal tightly and macerate in a dark cabinet for 6 weeks, shaking regularly.\n3. Press through layered cheesecloth and transfer to amber bottles.",
         "Discontinue astragalus during acute high fevers; consult a practitioner if autoimmune."),
        ("Nettle & Eyebright Seasonal Tea", "infusion", "Mineral-dense leaf infusion traditionally brewed to maintain clear sinuses during high-pollen seasons.",
         "1 tbsp dried stinging nettle leaf; 1 tsp dried eyebright herb; 1/2 tsp peppermint; 1 cup (240 ml) boiling water.",
         "Drink 1 to 2 cups daily beginning early spring.", "Drink fresh; refrigerate unused infusion for no longer than 24 hours.",
         "1. Place nettle, eyebright, and peppermint in a heatproof jar or infuser.\n2. Pour boiling water over herbs, cover, and steep for 15 minutes.\n3. Strain carefully and enjoy plain or with lemon.",
         "Use only thoroughly dried or cooked nettle leaf; fresh nettle stings skin."),
        ("Spiced Fire Cider Herbal Oxymel", "oxymel", "Invigorating sweet-and-sour vinegar tonic infused with pungent roots and aromatic kitchen herbs.",
         "1/4 cup grated horseradish; 1/4 cup grated ginger; 4 garlic cloves; 1/2 lemon; 2 cups apple cider vinegar; 1/3 cup honey.",
         "Take 1 tbsp straight or diluted in warm water each morning.", "Store in a cool pantry or refrigerator for up to 6 months.",
         "1. Layer roots, garlic, and sliced lemon in a quart glass jar.\n2. Cover completely with raw apple cider vinegar using a parchment-lined lid.\n3. Infuse 3 weeks, strain, and whisk in raw honey to taste.",
         "Dilute with water if you experience acid sensitivity or stomach irritation.")
    ]),
    ("GROUP 03", "RESPIRATORY, ORAL & THROAT", "herbal_infusion", [
        ("Thyme & Marshmallow Throat Infusion", "infusion", "Soothing demulcent and aromatic tea crafted to coat dry throat tissues and ease seasonal irritation.",
         "1 tbsp dried marshmallow root; 1 tsp garden thyme; 1 cup (240 ml) room-temperature water; 1 tsp honey.",
         "Sip slowly 2 to 3 times daily as needed for throat comfort.", "Prepare fresh daily; keep covered in the refrigerator up to 24 hours.",
         "1. Cold-infuse marshmallow root in room-temperature water for 2 hours to extract mucilage.\n2. Strain liquid, warm gently without boiling, and steep thyme for 7 minutes.\n3. Strain again, add honey, and sip slowly.",
         "Take marshmallow root at least 2 hours apart from oral medications."),
        ("Mullein & Elecampane Chest Decoction", "decoction", "Traditional respiratory blend pairing velvety mullein leaf with aromatic elecampane root.",
         "1 tsp dried elecampane root; 1 tbsp dried mullein leaf; 1/2 tsp licorice root; 1.5 cups (360 ml) water.",
         "Drink 1/2 cup warm up to twice daily.", "Store refrigerated in a glass jar for up to 48 hours.",
         "1. Simmer elecampane and licorice roots gently in covered water for 12 minutes.\n2. Turn off heat, stir in mullein leaf, and steep covered for 10 minutes.\n3. Strain through a coffee filter to remove fine mullein hairs.",
         "Always filter mullein tea carefully to avoid throat tickling from leaf fuzz."),
        ("Clove & Sage Herbal Mouth Rinse", "infusion", "Astringent, aromatic botanical gargle formulated to freshen breath and tone gum tissue.",
         "1 tbsp dried garden sage leaf; 6 whole cloves; 1/4 tsp sea salt; 1 cup (240 ml) boiling water.",
         "Gargle and swish 2 tbsp for 30 seconds after brushing, then spit.", "Store in a glass bottle in the refrigerator for up to 5 days.",
         "1. Pour boiling water over sage leaves and whole cloves in a covered jar.\n2. Steep until completely cool, about 30 minutes, then strain.\n3. Dissolve sea salt into the infusion and bottle.",
         "For rinsing and gargling only; spit out after use."),
        ("Pine Needle & Honey Winter Syrup", "syrup", "Resinous evergreen syrup capturing crisp forest aromatics for cold-weather respiratory support.",
         "1 cup fresh clean white pine needles; 1.5 cups (360 ml) water; 1/2 cup raw wildflower honey; 1 strip lemon peel.",
         "Take 1 tsp to 1 tbsp up to 3 times daily.", "Keep refrigerated in a clean glass bottle for up to 6 weeks.",
         "1. Chop pine needles finely and simmer gently with lemon peel in covered water for 20 minutes.\n2. Let steep off heat for 1 hour, then strain through fine cloth.\n3. Stir honey into lukewarm liquid until dissolved.",
         "Positively identify edible Pinus species; avoid toxic yew or ponderosa pine.")
    ]),
    ("GROUP 04", "DIGESTIVE & GUT HEALTH", "herbal_tincture", [
        ("Peppermint & Fennel After-Meal Tea", "infusion", "Crisp carminative tea blended to ease post-meal fullness, gas, and sluggish digestion.",
         "1 tbsp dried peppermint leaf; 1 tsp lightly crushed fennel seeds; 1/2 tsp chamomile; 1 cup (240 ml) boiling water.",
         "Drink 1 warm cup 15 to 20 minutes after heavy meals.", "Best brewed fresh per serving; refrigerate leftovers up to 24 hours.",
         "1. Lightly crush fennel seeds in a mortar to release essential oils.\n2. Combine with peppermint and chamomile in a covered mug.\n3. Steep in boiling water for 8 to 10 minutes and strain.",
         "Avoid large amounts of peppermint if prone to severe acid reflux."),
        ("Gentian & Orange Peel Digestive Bitters", "tincture", "Classic bitter aperitif tincture formulated to stimulate natural digestive enzymes before meals.",
         "1/2 oz (14 g) dried gentian root; 1 oz (28 g) dried bitter orange peel; 1/2 tsp cardamom pods; 8 oz (240 ml) 45% alcohol.",
         "Place 15 to 20 drops on the tongue 10 minutes before eating.", "Shelf-stable in an amber dropper bottle for up to 4 years.",
         "1. Place chopped gentian root, orange peel, and crushed cardamom in a glass jar.\n2. Cover with alcohol, seal tightly, and shake daily for 3 to 4 weeks.\n3. Strain through fine mesh and transfer to dropper bottles.",
         "Contraindicated in active stomach ulcers or acute gastritis."),
        ("Ginger & Turmeric Gut-Soothing Decoction", "decoction", "Warming rhizome brew designed to calm digestive discomfort and support healthy gut motility.",
         "1 tbsp sliced fresh ginger; 1 tsp sliced fresh turmeric; pinch of black pepper; 1.5 cups (360 ml) water; lemon wedge.",
         "Sip 1 cup warm in the morning or after meals.", "Refrigerate in a sealed jar for up to 3 days.",
         "1. Simmer ginger, turmeric, and black pepper in covered water for 12 minutes.\n2. Remove from heat and let stand covered for 5 minutes.\n3. Strain into a mug and finish with fresh lemon juice.",
         "Consult a healthcare provider if taking blood-thinning medications."),
        ("Slippery Elm & Cinnamon Demulcent Paste", "electuary", "Nourishing botanical electuary that forms a gentle protective coating along the digestive tract.",
         "2 tbsp slippery elm inner bark powder; 1/2 tsp Ceylon cinnamon; 2 to 3 tbsp raw honey or warm water.",
         "Take 1 tsp followed by a full glass of water before meals.", "Store honey-based paste in a cool airtight jar for up to 2 months.",
         "1. Whisk slippery elm powder and Ceylon cinnamon together in a small dry bowl.\n2. Slowly fold in raw honey until a smooth, thick paste forms.\n3. Transfer to a clean glass jar and label clearly.",
         "Always follow with plenty of water and separate from medications by 2 hours.")
    ]),
    ("GROUP 05", "LIVER & GALLBLADDER WELLNESS", "herbal_tincture", [
        ("Dandelion & Chicory Roasted Root Brew", "decoction", "Rich, coffee-like roasted root decoction traditionally used to support healthy bile flow and liver function.",
         "1 tbsp roasted dandelion root; 1 tsp roasted chicory root; 1/4 tsp cinnamon; 1.5 cups (360 ml) water.",
         "Enjoy 1 cup each morning as a nourishing herbal coffee alternative.", "Keep refrigerated up to 48 hours and rewarm gently.",
         "1. Place dandelion root, chicory root, and cinnamon into a small saucepan with cold water.\n2. Bring to a gentle simmer, cover, and cook on low for 15 minutes.\n3. Strain through fine mesh and serve plain or with oat milk.",
         "Avoid if you have known bile duct obstruction or gallstones without medical advice."),
        ("Milk Thistle & Artichoke Leaf Tincture", "tincture", "Potent hepatoprotective seed and leaf extract crafted to support liver cell resilience.",
         "1.5 oz (42 g) freshly ground milk thistle seeds; 1 oz (28 g) dried artichoke leaf; 10 oz (300 ml) 50% alcohol.",
         "Take 35 to 45 drops in water twice daily before meals.", "Store in an amber glass dropper bottle for up to 3 years.",
         "1. Grind milk thistle seeds coarsely in a clean spice grinder just before macerating.\n2. Combine with artichoke leaf in a jar and submerge fully in alcohol.\n3. Macerate 4 weeks, shaking daily, then press and bottle.",
         "Generally well tolerated; avoid if allergic to Asteraceae family plants."),
        ("Burdock & Yellow Dock Alterative Decoction", "decoction", "Earthy traditional root formula supporting natural metabolic elimination and skin clarity.",
         "1 tbsp dried burdock root; 1 tsp dried yellow dock root; 1/2 tsp ginger; 2 cups (480 ml) water.",
         "Drink 1/2 cup twice daily for 2 to 3 weeks.", "Refrigerate in a glass jar for up to 3 days.",
         "1. Combine chopped roots and ginger with cold water in a covered pot.\n2. Simmer gently for 20 minutes until aromatic and deeply colored.\n3. Strain thoroughly and drink warm.",
         "Yellow dock contains mild anthraquinones; discontinue if loose stools occur."),
        ("Schisandra & Goji Berry Liver Elixir", "elixir", "Five-flavor berry tonic combining adaptogenic schisandra berries with antioxidant-rich goji berries.",
         "2 tbsp dried schisandra berries; 2 tbsp dried goji berries; 8 oz (240 ml) brandy or glycerin; 3 tbsp raw honey.",
         "Take 1 tsp to 1 tbsp daily as a restorative tonic.", "Store in a cool dark cupboard for up to 1 year.",
         "1. Place schisandra and goji berries in a clean glass pint jar.\n2. Add raw honey and fill jar with brandy or vegetable glycerin.\n3. Shake well daily for 4 weeks, strain, and bottle.",
         "Avoid schisandra during pregnancy or in cases of elevated intracranial pressure.")
    ]),
    ("GROUP 06", "HEART & CIRCULATORY WELLNESS", "herbal_infusion", [
        ("Hawthorn Berry, Leaf & Flower Infusion", "infusion", "Classic botanical heart tonic combining astringent berries with delicate blossoms and leaves.",
         "1 tbsp dried hawthorn berries; 1 tsp dried hawthorn leaf and flower; 1/4 tsp hibiscus; 1.5 cups (360 ml) water.",
         "Drink 1 cup daily over several weeks for steady tonic support.", "Store refrigerated for up to 48 hours.",
         "1. Simmer crushed hawthorn berries gently in water for 10 minutes.\n2. Remove from heat, add hawthorn leaf/flower and hibiscus, and steep covered 10 minutes.\n3. Strain and enjoy warm or chilled.",
         "Consult a cardiologist before combining hawthorn with prescription heart medications."),
        ("Hibiscus & Rosehip Ruby Circulation Tea", "infusion", "Tart, ruby-red botanical infusion packed with natural polyphenols and vitamin C.",
         "1 tbsp dried hibiscus calyces; 1 tbsp crushed rosehips; 1/2 cinnamon stick; 1.5 cups (360 ml) boiling water.",
         "Drink 1 to 2 cups daily, served either warm or over ice.", "Keeps fresh in a glass pitcher in the refrigerator for up to 3 days.",
         "1. Place hibiscus, rosehips, and cinnamon in a heatproof glass teapot.\n2. Pour boiling water over ingredients, cover, and steep for 15 minutes.\n3. Strain through fine mesh to catch any rosehip hairs.",
         "Hibiscus may gently lower blood pressure; monitor if already hypotensive."),
        ("Cayenne & Ginger Warming Foot Oil", "infused_oil", "Stimulating topical massage oil formulated to warm cold extremities and encourage local circulation.",
         "1 tbsp dried ginger powder; 1/2 tsp cayenne pepper; 1/2 cup (120 ml) sweet almond or olive oil.",
         "Massage a small amount into soles of feet and calves as needed.", "Store in a dark glass bottle in a cool place for up to 6 months.",
         "1. Warm oil, ginger, and cayenne gently in a double boiler over low heat for 45 minutes.\n2. Cool completely and strain carefully through layered cheesecloth.\n3. Bottle and label clearly for external use only.",
         "External use only; wash hands thoroughly and avoid contact with eyes or broken skin."),
        ("Linden Blossom & Motherwort Calm Tonic", "tincture", "Soothing botanical blend used traditionally to calm nervous palpitations and emotional tension.",
         "1 oz (28 g) dried linden flowers; 1 oz (28 g) dried motherwort aerial parts; 8 oz (240 ml) 40% alcohol.",
         "Take 25 to 35 drops in water up to twice daily.", "Store in a dark dropper bottle for up to 3 years.",
         "1. Place linden blossoms and chopped motherwort in a clean glass jar.\n2. Cover completely with alcohol, seal tightly, and macerate for 4 weeks.\n3. Strain, press herbs firmly, and bottle in amber glass.",
         "Avoid motherwort during pregnancy or if experiencing heavy menstrual bleeding.")
    ]),
    ("GROUP 07", "KIDNEY, URINARY & BLADDER", "herbal_infusion", [
        ("Corn Silk & Marshmallow Soothing Tea", "infusion", "Gentle, cooling mucilaginous infusion crafted to comfort delicate urinary tract tissues.",
         "2 tbsp dried organic corn silk; 1 tbsp dried marshmallow root; 2 cups (480 ml) warm water.",
         "Drink 1 cup twice daily alongside plenty of plain water.", "Prepare fresh daily; refrigerate unused portion up to 24 hours.",
         "1. Place corn silk and marshmallow root into a glass jar with warm water.\n2. Cover and steep for 30 to 45 minutes, stirring occasionally.\n3. Strain thoroughly through fine mesh and sip slowly.",
         "Seek prompt medical evaluation if urinary discomfort is accompanied by fever or back pain."),
        ("Dandelion Leaf & Parsley Mineral Infusion", "infusion", "Potassium-rich green leaf infusion supporting gentle fluid balance without depleting electrolytes.",
         "1 tbsp dried dandelion leaf; 1 tsp dried parsley leaf; 1 slice fresh lemon; 1 cup (240 ml) boiling water.",
         "Drink 1 cup in the morning or early afternoon.", "Consume fresh within 24 hours.",
         "1. Combine dandelion leaf and parsley in a warmed mug or French press.\n2. Pour boiling water over herbs, cover, and steep for 10 to 12 minutes.\n3. Strain and add a squeeze of fresh lemon.",
         "Avoid diuretic herbs if you have severe kidney disease or take prescription diuretics."),
        ("Cranberry & Buchu Leaf Urinary Tincture", "tincture", "Astringent, aromatic leaf and berry extract formulated for short-term urinary tract hygiene.",
         "1 oz (28 g) dried buchu leaf; 1 oz (28 g) dried unsweetened cranberries; 8 oz (240 ml) 45% alcohol.",
         "Take 30 drops in a full glass of water 3 times daily for up to 7 days.", "Shelf-stable in an amber dropper bottle for 3 years.",
         "1. Chop cranberries coarsely and combine with buchu leaf in a glass jar.\n2. Pour alcohol over herbs until completely submerged and seal.\n3. Macerate 4 weeks, strain through cheesecloth, and bottle.",
         "Intended for short-term use only; avoid buchu during pregnancy."),
        ("Horsetail & Nettle Silica Decoction", "decoction", "Mineral-rich botanical decoction supplying natural silica and trace minerals for connective tissues.",
         "1 tbsp dried spring horsetail herb; 1 tbsp dried nettle leaf; 2 cups (480 ml) water.",
         "Drink 1/2 cup once daily for up to 2 weeks at a time.", "Store refrigerated for up to 48 hours.",
         "1. Simmer horsetail gently in covered water for 10 minutes to release silica.\n2. Remove from heat, add nettle leaf, and steep covered for 10 minutes.\n3. Strain well through fine mesh.",
         "Use only verified Equisetum arvense; ensure adequate thiamine intake with long-term use.")
    ]),
    ("GROUP 08", "WOMEN'S WELLNESS", "herbal_infusion", [
        ("Red Raspberry Leaf & Nettle Tonic Tea", "infusion", "Classic mineral-rich uterine and nutritive tea favored across reproductive life stages.",
         "1 tbsp dried red raspberry leaf; 1 tbsp dried nettle leaf; 1/2 tsp spearmint; 1.5 cups (360 ml) boiling water.",
         "Drink 1 to 2 cups daily as a nourishing mineral infusion.", "Store refrigerated in a glass jar for up to 36 hours.",
         "1. Combine raspberry leaf, nettle, and spearmint in a quart mason jar.\n2. Pour boiling water over herbs, seal lid, and steep for 20 minutes.\n3. Strain and enjoy warm or iced.",
         "Consult a midwife or physician before using herbal tonics during pregnancy."),
        ("Cramp Bark & Ginger Comfort Decoction", "decoction", "Warming antispasmodic bark and root brew crafted to ease monthly abdominal tension.",
         "1 tbsp dried cramp bark; 1 tsp sliced fresh ginger; 1/2 tsp cinnamon chips; 1.5 cups (360 ml) water.",
         "Sip 1/2 cup warm every 3 to 4 hours during menstrual discomfort.", "Keep refrigerated in a glass jar for up to 48 hours.",
         "1. Place cramp bark, ginger, and cinnamon in a small saucepan with water.\n2. Simmer gently covered over low heat for 15 minutes.\n3. Strain into a warm mug and sweeten lightly if desired.",
         "Source true Viburnum opulus cramp bark from reputable herbal suppliers."),
        ("Chaste Tree (Vitex) Berry Tincture", "tincture", "Traditional Mediterranean berry extract used to support natural progesterone balance and cycle regularity.",
         "2 oz (56 g) whole dried chaste tree berries; 8 oz (240 ml) 50% alcohol.",
         "Take 30 to 40 drops in water each morning upon waking.", "Keeps stable in a dark glass dropper bottle for up to 3 years.",
         "1. Crush chaste berries lightly in a mortar to crack the outer hulls.\n2. Transfer to a clean glass jar, cover with alcohol, and seal tightly.\n3. Shake daily for 6 weeks, strain through cheesecloth, and bottle.",
         "Avoid during pregnancy, nursing, or when using hormonal contraceptives."),
        ("Rose Petal & Shatavari Nourishing Elixir", "elixir", "Cooling, restorative botanical elixir blending Ayurvedic shatavari root with fragrant damask rose.",
         "1 oz (28 g) dried shatavari root; 1/2 oz (14 g) organic red rose petals; 6 oz brandy; 3 oz raw honey.",
         "Take 1 tsp to 1 tbsp daily in warm milk or herbal tea.", "Store in a cool dark cabinet for up to 1 year.",
         "1. Combine chopped shatavari root and rose petals in a clean glass jar.\n2. Stir in raw honey, top with brandy, and seal tightly.\n3. Macerate for 4 weeks, shaking every few days, then strain and bottle.",
         "Avoid shatavari if allergic to asparagus family plants.")
    ]),
    ("GROUP 09", "MEN'S WELLNESS", "herbal_tincture", [
        ("Ashwagandha & Cardamom Spiced Decoction", "decoction", "Grounding adaptogenic root preparation traditionally simmered to restore physical stamina and calm.",
         "1 tbsp dried ashwagandha root; 3 crushed green cardamom pods; 1/4 tsp cinnamon; 1.5 cups (360 ml) milk or water.",
         "Drink 1 warm cup in the evening or after physical exertion.", "Consume fresh; refrigerate leftovers up to 24 hours.",
         "1. Simmer ashwagandha root and crushed cardamom gently in covered liquid for 15 minutes.\n2. Strain through fine mesh into a mug.\n3. Stir in a touch of raw honey if desired.",
         "Avoid ashwagandha during pregnancy or in cases of hyperthyroidism."),
        ("Saw Palmetto & Nettle Root Tincture", "tincture", "Targeted berry and root extract formulated to support healthy prostate and urinary comfort.",
         "1.5 oz (42 g) dried saw palmetto berries; 1.5 oz (42 g) dried stinging nettle root; 10 oz (300 ml) 55% alcohol.",
         "Take 40 drops in water twice daily with meals.", "Store in a dark amber dropper bottle for up to 4 years.",
         "1. Crush saw palmetto berries slightly and combine with chopped nettle root in a jar.\n2. Cover with high-proof alcohol, seal, and macerate for 6 weeks.\n3. Press firmly through muslin and transfer to dropper bottles.",
         "Consult a physician for routine prostate screenings and medical guidance."),
        ("Rhodiola & Eleuthero Endurance Tincture", "tincture", "Invigorating adaptogenic root formula supporting mental focus, oxygen utilization, and physical stamina.",
         "1 oz (28 g) dried rhodiola rosea root; 1 oz (28 g) dried eleuthero root; 8 oz (240 ml) 45% alcohol.",
         "Take 30 drops in water in the morning and early afternoon.", "Shelf-stable in an amber dropper bottle for 3 to 5 years.",
         "1. Place chopped rhodiola and eleuthero roots in a clean glass pint jar.\n2. Submerge fully in alcohol, cap tightly, and shake daily for 4 weeks.\n3. Strain through fine mesh and bottle.",
         "Take earlier in the day as rhodiola may feel overly stimulating near bedtime."),
        ("Pumpkin Seed & Zinc Mineral Electuary", "electuary", "Nutrient-dense seed and spice paste rich in natural zinc, magnesium, and essential fatty acids.",
         "1/2 cup raw pumpkin seeds; 1 tsp ground ginger; 1/2 tsp Ceylon cinnamon; 3 tbsp raw honey.",
         "Take 1 tbsp daily as a nourishing mid-morning spoonful.", "Store refrigerated in a sealed glass jar for up to 1 month.",
         "1. Grind raw pumpkin seeds into a fine meal using a dry spice grinder.\n2. Mix thoroughly with ginger, cinnamon, and raw honey until cohesive.\n3. Pack into a clean glass jar and chill.",
         "Contains seeds; store chilled to preserve delicate essential fatty acids.")
    ]),
    ("GROUP 10", "MUSCULOSKELETAL & JOINT", "herbal_salve", [
        ("Arnica & St. John's Wort Relief Salve", "salve", "Soothing botanical balm crafted for external massage over sore muscles, bruises, and tired joints.",
         "1/2 cup (120 ml) arnica-infused olive oil; 1/4 cup (60 ml) St. John's wort oil; 2 tbsp beeswax pastilles.",
         "Massage gently onto intact skin over sore areas up to 3 times daily.", "Store in a cool, dark place in metal tins for up to 1 year.",
         "1. Melt beeswax gently with infused oils in a double boiler over low heat.\n2. Remove from heat immediately once clear and pour into clean tins.\n3. Allow to cool undisturbed until solid before capping.",
         "External use only; never apply arnica to broken, abraded, or open skin."),
        ("Turmeric & Boswellia Golden Joint Paste", "electuary", "Concentrated warming spice preparation formulated to support post-exercise joint comfort.",
         "1/4 cup organic turmeric powder; 1 tbsp boswellia powder; 1 tsp black pepper; 1/2 cup water; 2 tbsp coconut oil.",
         "Whisk 1/2 to 1 tsp into warm milk or tea once or twice daily.", "Keep refrigerated in a glass jar for up to 2 weeks.",
         "1. Simmer turmeric, boswellia, and water over low heat for 7 minutes until thick.\n2. Remove from heat and whisk in black pepper and virgin coconut oil.\n3. Cool completely and transfer to a clean glass jar.",
         "Consult a doctor if you have gallstones or take blood-thinning medications."),
        ("Willow Bark & Meadowsweet Tea", "decoction", "Traditional salicylate-rich bark and blossom brew used for occasional musculoskeletal aches.",
         "1 tsp dried white willow bark; 1 tsp dried meadowsweet herb; 1/2 tsp ginger; 1.5 cups (360 ml) water.",
         "Drink 1 cup warm up to twice daily as needed.", "Best consumed fresh; store refrigerated up to 24 hours.",
         "1. Simmer white willow bark and ginger gently in covered water for 12 minutes.\n2. Turn off heat, add meadowsweet, and steep covered for 8 minutes.\n3. Strain well and sip warm.",
         "Avoid if allergic to aspirin (salicylates) or under 18 years of age."),
        ("Comfrey & Calendula Compress", "compress", "Mineral-rich external herbal soak traditionally applied to strained ligaments and stiff joints.",
         "2 tbsp dried comfrey leaf; 1 tbsp dried calendula flowers; 2 cups (480 ml) boiling water.",
         "Soak a clean cotton cloth in warm liquid and hold over area for 15 minutes.", "Prepare fresh for each topical application.",
         "1. Steep comfrey leaf and calendula blossoms in covered boiling water for 20 minutes.\n2. Strain thoroughly and allow liquid to cool to a comfortably warm temperature.\n3. Saturate a clean flannel cloth, wring lightly, and apply externally.",
         "For external topical application only on intact skin; do not ingest comfrey.")
    ]),
    ("GROUP 11", "SKIN, HAIR & BEAUTY", "herbal_salve", [
        ("Calendula & Chamomile Skin-Repair Balm", "salve", "Ultra-gentle golden botanical salve designed to nourish dry hands, chapped lips, and rough patches.",
         "3/4 cup (180 ml) calendula-infused jojoba oil; 2 tbsp beeswax; 1 tsp vitamin E oil; 5 drops lavender essential oil.",
         "Apply thinly to clean dry skin as often as needed.", "Keeps fresh in a cool cabinet for up to 12 months.",
         "1. Melt beeswax and calendula oil together in a heatproof glass measuring cup over simmering water.\n2. Remove from heat, stir in vitamin E and lavender oil.\n3. Pour into clean jars and let set completely.",
         "Perform a small patch test on inner forearm before widespread use."),
        ("Rosewater & Witch Hazel Botanical Toner", "infused_oil", "Refreshing alcohol-free facial mist crafted to tone pores and hydrate skin naturally.",
         "1/2 cup (120 ml) pure organic rose hydrosol; 1/4 cup (60 ml) alcohol-free witch hazel; 1 tsp vegetable glycerin.",
         "Mist onto clean face morning and evening before moisturizing.", "Store in a glass spray bottle in a cool place for up to 3 months.",
         "1. Combine rose hydrosol, witch hazel, and glycerin in a sterilized glass spray bottle.\n2. Cap tightly and shake gently for 15 seconds to blend.\n3. Label with preparation date.",
         "For external facial use only; avoid direct spray into eyes."),
        ("Rosemary & Nettle Scalp Rinse", "infusion", "Invigorating herbal hair rinse formulated to clarify buildup and encourage healthy scalp circulation.",
         "2 tbsp dried rosemary needles; 2 tbsp dried nettle leaf; 2 tbsp apple cider vinegar; 2 cups (480 ml) boiling water.",
         "Pour over clean hair after shampooing, massage scalp, and rinse lightly.", "Use fresh within 48 hours of brewing.",
         "1. Steep rosemary and nettle in covered boiling water for 25 minutes until dark.\n2. Strain thoroughly through fine mesh and cool to room temperature.\n3. Stir in raw apple cider vinegar before pouring into a rinse bottle.",
         "Avoid contact with eyes; rinse with cool water if irritation occurs."),
        ("Oatmeal & Marshmallow Soothing Bath Soak", "compress", "Creamy, skin-calming herbal bath sachet designed to relieve dry, itchy, or sun-exposed skin.",
         "1/2 cup colloidal rolled oats; 2 tbsp dried calendula petals; 2 tbsp marshmallow root powder; muslin bag.",
         "Steep bag under warm running bathwater and soak for 15 to 20 minutes.", "Store dry bath sachets in an airtight jar for up to 6 months.",
         "1. Pulse rolled oats in a clean blender until a fine powder forms.\n2. Toss oats with calendula petals and marshmallow powder, then spoon into a drawstring muslin bag.\n3. Squeeze bag gently in bathwater to release milky extracts.",
         "Tub surfaces may become slippery; step carefully when exiting bath.")
    ]),
    ("GROUP 12", "METABOLIC WELLNESS", "herbal_infusion", [
        ("Ceylon Cinnamon & Fenugreek Seed Tea", "decoction", "Warming aromatic seed and bark brew traditionally enjoyed after meals to support steady energy.",
         "1 tsp lightly crushed fenugreek seeds; 1 Ceylon cinnamon stick; 1/2 tsp dried ginger; 1.5 cups (360 ml) water.",
         "Drink 1 warm cup 15 minutes before or after carbohydrate-rich meals.", "Refrigerate in a sealed jar for up to 48 hours.",
         "1. Simmer fenugreek seeds, Ceylon cinnamon, and ginger in covered water for 12 minutes.\n2. Remove from heat and let steep covered for 5 minutes.\n3. Strain into a mug and enjoy warm.",
         "Use true Ceylon cinnamon rather than Cassia for regular daily consumption."),
        ("Gymnema & Tulsi (Holy Basil) Infusion", "infusion", "Balancing Ayurvedic leaf blend used to curb sweet cravings and support metabolic equilibrium.",
         "1 tsp dried tulsi (holy basil) leaf; 1/2 tsp dried gymnema sylvestre leaf; 1 cup (240 ml) boiling water.",
         "Sip 1 cup mid-afternoon when sugar cravings arise.", "Consume fresh; store unused tea refrigerated up to 24 hours.",
         "1. Place tulsi and gymnema leaves into a warmed teapot or infuser.\n2. Pour boiling water over leaves, cover, and steep for 10 minutes.\n3. Strain and drink unsweetened.",
         "Monitor blood glucose closely if taking prescription blood-sugar medications."),
        ("Green Tea, Mint & Lemon Polyphenol Brew", "infusion", "Antioxidant-rich whole leaf infusion combining catechins with refreshing spearmint.",
         "1 tsp organic sencha green tea; 1 tbsp fresh spearmint leaves; 1 slice lemon; 1 cup (240 ml) 175°F (80°C) water.",
         "Drink 1 to 2 cups in the morning or early afternoon.", "Best brewed fresh to preserve delicate antioxidants.",
         "1. Allow boiled water to cool for 3 minutes so it does not scorch green tea leaves.\n2. Steep green tea and spearmint for 3 minutes, then strain immediately.\n3. Finish with a fresh slice of lemon.",
         "Contains natural caffeine; avoid late in the evening if sensitive."),
        ("Bitter Melon & Coriander Seed Decoction", "decoction", "Traditional cooling botanical decoction balanced with aromatic toasted coriander seeds.",
         "1 tbsp dried bitter melon slices; 1 tsp lightly crushed coriander seeds; 2 cups (480 ml) water.",
         "Drink 1/2 cup once daily with a meal.", "Store refrigerated in a glass jar for up to 48 hours.",
         "1. Simmer bitter melon slices and coriander seeds in covered water for 15 minutes.\n2. Strain thoroughly through fine mesh.\n3. Serve warm with a squeeze of lime to brighten the flavor.",
         "Avoid bitter melon during pregnancy or if prone to low blood sugar.")
    ]),
    ("GROUP 13", "HEALTHY AGING & VITALITY", "herbal_tincture", [
        ("Ginkgo & Gotu Kola Clarity Tincture", "tincture", "Time-honored leaf extract formulated to support microcirculation, memory recall, and mental sharpness.",
         "1 oz (28 g) dried ginkgo biloba leaf; 1 oz (28 g) dried gotu kola aerial parts; 8 oz (240 ml) 45% alcohol.",
         "Take 30 to 40 drops in water twice daily.", "Keeps stable in an amber dropper bottle for up to 4 years.",
         "1. Combine dried ginkgo and gotu kola leaves in a clean glass pint jar.\n2. Pour alcohol completely over herbs, seal tightly, and shake daily for 4 weeks.\n3. Press through layered cheesecloth and bottle.",
         "Consult a healthcare provider before combining ginkgo with anticoagulant drugs."),
        ("Rosemary & Sage Antioxidant Infusion", "infusion", "Aromatic Mediterranean culinary herb infusion celebrated for supporting cognitive vitality.",
         "1 tsp dried rosemary leaf; 1 tsp dried sage leaf; 1/2 tsp lemon peel; 1 cup (240 ml) boiling water.",
         "Enjoy 1 warm cup during afternoon study or creative work.", "Consume fresh within 24 hours.",
         "1. Place rosemary, sage, and lemon peel into a covered ceramic mug.\n2. Pour boiling water over herbs and cover tightly to trap essential oils.\n3. Steep for 10 minutes, strain, and sip warm.",
         "Avoid concentrated medicinal doses of sage during pregnancy or nursing."),
        ("Reishi & Chaga Dual-Extract Decoction", "decoction", "Deep, earthy functional mushroom decoction simmered slowly to extract beta-glucans and triterpenes.",
         "2 slices dried red reishi mushroom; 1 tbsp dried chaga chunks; 1/2 vanilla bean; 4 cups (960 ml) water.",
         "Drink 1 warm cup daily as a grounding longevity tonic.", "Store refrigerated in a glass jar for up to 5 days.",
         "1. Simmer reishi, chaga, and split vanilla bean in covered water on low heat for 45 minutes.\n2. Strain through fine cloth (mushroom pieces can be dried and reused once).\n3. Serve warm plain or blended with cacao.",
         "Consult a physician if taking blood thinners or immunosuppressant medications."),
        ("Bilberry & Eyebright Vision Support Tea", "infusion", "Anthocyanin-rich berry and botanical infusion supporting tired eyes after extended screen time.",
         "1 tbsp dried bilberries; 1 tsp dried eyebright herb; 1/2 tsp chamomile; 1.5 cups (360 ml) water.",
         "Drink 1 cup daily during periods of visual fatigue.", "Store refrigerated for up to 48 hours.",
         "1. Simmer dried bilberries gently in water for 8 minutes to soften berries.\n2. Turn off heat, add eyebright and chamomile, and steep covered for 10 minutes.\n3. Strain and drink warm.",
         "Source pure, unadulterated dried bilberries from reputable botanical suppliers.")
    ]),
    ("GROUP 14", "TRADITIONAL HERBAL FIRST AID", "herbal_salve", [
        ("Plantain & Yarrow Outdoor Field Salve", "salve", "Essential trail-bag balm formulated to soothe minor insect bites, nettle stings, and scrapes.",
         "1/2 cup (120 ml) plantain-infused olive oil; 1/4 cup (60 ml) yarrow-infused oil; 2 tbsp beeswax pastilles.",
         "Apply a clean layer to minor bug bites or intact minor skin irritations.", "Keep in a cool pack or cabinet for up to 1 year.",
         "1. Melt beeswax and infused herbal oils gently in a double boiler until completely liquid.\n2. Pour carefully into small travel-sized metal tins.\n3. Let cool undisturbed for 2 hours before sealing.",
         "Clean minor scrapes thoroughly with water first; seek medical care for deep wounds."),
        ("Aloe Vera & Lavender Cooling Gel", "compress", "Hydrating after-sun botanical gel designed to cool overheated, windburned, or minorly irritated skin.",
         "1/2 cup (120 ml) pure organic aloe vera gel; 1 tsp fractionated coconut oil; 8 drops lavender essential oil.",
         "Smooth gently over sun-exposed skin as needed for cooling relief.", "Store refrigerated in a glass jar for up to 3 weeks.",
         "1. Whisk pure aloe vera gel and fractionated coconut oil in a clean glass bowl.\n2. Stir in lavender essential oil until evenly dispersed.\n3. Transfer to a clean wide-mouth glass jar and chill.",
         "For minor superficial sunburn only; seek medical care for blistering burns."),
        ("Arnica & Comfrey Bruise Poultice", "poultice", "Traditional external herbal mash applied over intact skin to support recovery after minor bumps.",
         "2 tbsp dried comfrey leaf; 1 tbsp dried arnica flowers; 3 to 4 tbsp hot water; clean gauze.",
         "Apply warm paste wrapped in gauze over intact bruised skin for 15 minutes.", "Prepare fresh for immediate single-use topical application.",
         "1. Place comfrey leaf and arnica flowers in a small bowl and add just enough hot water to moisten.\n2. Mash with a spoon into a cohesive warm paste and cool to skin-safe temperature.\n3. Spread onto clean gauze, apply to intact skin, and rinse afterward.",
         "Strictly external use on unbroken skin only; never apply over open cuts."),
        ("Lavender & Tea Tree Purifying Spray", "infused_oil", "Crisp aromatic botanical mist for refreshing hands, yoga mats, and outdoor gear naturally.",
         "1/2 cup (120 ml) distilled water; 2 tbsp 70% alcohol or witch hazel; 12 drops lavender oil; 8 drops tea tree oil.",
         "Shake well before each use and mist onto hands or surfaces.", "Store in an amber glass spray bottle for up to 6 months.",
         "1. Add essential oils to alcohol or witch hazel in a 4 oz amber glass spray bottle.\n2. Swirl gently to disperse oils, then top with distilled water.\n3. Cap tightly and attach a clear waterproof label.",
         "Keep out of reach of children and pets; avoid spraying near eyes.")
    ])
]

def draw_botanical_icon(c, kind, cx, cy, scale=1.0):
    c.saveState()
    c.translate(cx, cy)
    c.scale(scale, scale)
    c.setLineWidth(1.1)

    if kind == "infusion":
        c.setStrokeColor(SAGE_DARK)
        c.setFillColor(SAGE_LIGHT)
        c.roundRect(-16, -12, 26, 16, 4, stroke=1, fill=1)
        c.arc(8, -9, 16, 1, -90, 180)
        c.line(-20, -14, 14, -14)
        c.line(-4, 4, -4, 16)
        c.setFillColor(GOLD_BRIGHT)
        c.circle(-4, 18, 3.2, stroke=1, fill=1)
        c.setFillColor(colors.white)
        for deg in range(0, 360, 60):
            rad = math.radians(deg)
            c.circle(-4 + math.cos(rad)*5.5, 18 + math.sin(rad)*5.5, 2.2, stroke=1, fill=1)

    elif kind == "tincture":
        c.setStrokeColor(PLUM_DARK)
        c.setFillColor(GOLD_SOFT)
        c.roundRect(-10, -15, 18, 22, 3, stroke=1, fill=1)
        c.setFillColor(PLUM_DARK)
        c.rect(-6, 7, 10, 5, stroke=1, fill=1)
        c.roundRect(-4, 12, 6, 7, 2, stroke=1, fill=1)
        c.setStrokeColor(SAGE_DARK)
        c.line(12, -14, 12, 12)
        for ly in [-6, 1, 8]:
            c.ellipse(12, ly, 19, ly+4, stroke=1, fill=0)

    elif kind in ("syrup", "elixir", "oxymel"):
        c.setStrokeColor(PLUM_DARK)
        c.setFillColor(PLUM_MID)
        c.roundRect(-11, -15, 20, 21, 5, stroke=1, fill=1)
        c.setFillColor(GOLD_BRIGHT)
        c.rect(-5, 6, 8, 7, stroke=1, fill=1)
        c.setStrokeColor(SAGE_DARK)
        c.line(12, -12, 15, 10)
        c.setFillColor(PLUM_DARK)
        for bx, by in [(11, 2), (16, 5), (13, 9)]:
            c.circle(bx, by, 2.5, stroke=0, fill=1)

    elif kind == "decoction":
        c.setStrokeColor(SAGE_DARK)
        c.setFillColor(SAGE_HEADER)
        c.roundRect(-15, -13, 28, 15, 3, stroke=1, fill=1)
        c.line(-18, -2, -15, -2)
        c.line(13, -2, 16, -2)
        c.line(-6, 6, -4, 14)
        c.line(0, 5, 2, 15)
        c.line(6, 6, 8, 13)

    else:
        c.setStrokeColor(SAGE_DARK)
        c.setFillColor(GOLD_BRIGHT)
        c.roundRect(-14, -14, 26, 13, 3, stroke=1, fill=1)
        c.setFillColor(SAGE_DARK)
        c.rect(-15, -1, 28, 4, stroke=1, fill=1)
        c.line(0, 3, 0, 17)
        c.setFillColor(SAGE_LIGHT)
        c.ellipse(-8, 7, 0, 13, stroke=1, fill=1)
        c.ellipse(0, 9, 8, 15, stroke=1, fill=1)

    c.restoreState()

def draw_wrapped_block(c, text, x, y, max_w, font="Helvetica", size=7.6, leading=10.2, color=INK, max_lines=None):
    c.saveState()
    c.setFont(font, size)
    c.setFillColor(color)
    lines = []
    for para in text.split("\n"):
        lines.extend(simpleSplit(para, font, size, max_w))
    if max_lines is not None:
        lines = lines[:max_lines]
    for ln in lines:
        c.drawString(x, y, ln)
        y -= leading
    c.restoreState()
    return y

def draw_page_header_footer(c, W, H, page_num, section_label):
    c.saveState()
    margin = 0.55 * inch
    c.setStrokeColor(SAGE_DARK)
    c.setLineWidth(0.75)
    c.line(margin, H - 0.50 * inch, W - margin, H - 0.50 * inch)
    c.setFont("Times-Italic", 8.5)
    c.setFillColor(MUTED)
    c.drawString(margin, H - 0.43 * inch, "THE HERBAL APOTHECARY HANDBOOK")
    c.setFont("Helvetica-Bold", 7.8)
    c.setFillColor(SAGE_DARK)
    c.drawRightString(W - margin, H - 0.43 * inch, section_label)

    c.setStrokeColor(BORDER_GRAY)
    c.setLineWidth(0.5)
    c.line(margin, 0.52 * inch, W - margin, 0.52 * inch)
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(MUTED)
    c.drawCentredString(W / 2, 0.36 * inch, f"— {page_num} —")
    c.restoreState()

def draw_recipe_card(c, x, y_top, card_w, card_h, rec_num, recipe):
    title, kind, intro, ingred, rec_use, storage, instr, safety = recipe
    c.saveState()
    c.setStrokeColor(BORDER_GRAY)
    c.setLineWidth(0.75)
    c.setFillColor(colors.white)
    c.rect(x, y_top - card_h, card_w, card_h, fill=1, stroke=1)

    bar_h = 0.25 * inch
    c.setFillColor(SAGE_LIGHT)
    c.rect(x, y_top - bar_h, card_w, bar_h, fill=1, stroke=0)
    c.setStrokeColor(BORDER_GRAY)
    c.line(x, y_top - bar_h, x + card_w, y_top - bar_h)

    c.setFillColor(SAGE_DARK)
    c.circle(x + 0.16 * inch, y_top - bar_h / 2, 0.095 * inch, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 6.8)
    c.drawCentredString(x + 0.16 * inch, y_top - bar_h / 2 - 2.3, f"{rec_num:02d}")

    c.setFillColor(PLUM_DARK)
    c.setFont("Times-Bold", 9.6)
    c.drawString(x + 0.31 * inch, y_top - bar_h / 2 - 3.2, title)

    note_h = 0.31 * inch
    note_y = y_top - card_h + note_h
    c.setFillColor(SAGE_LIGHT)
    c.rect(x, y_top - card_h, card_w, note_h, fill=1, stroke=0)
    c.setStrokeColor(BORDER_GRAY)
    c.line(x, note_y, x + card_w, note_y)

    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 7.0)
    c.drawString(x + 0.09 * inch, note_y - 10.5, "Safety Note:")
    draw_wrapped_block(c, safety, x + 0.72 * inch, note_y - 10.5, card_w - 0.80 * inch,
                       font="Helvetica", size=6.9, leading=8.8, color=INK, max_lines=2)

    body_top = y_top - bar_h - 0.08 * inch
    pad = 0.08 * inch
    col1_w = card_w * 0.27
    col2_w = card_w * 0.36
    col3_w = card_w - col1_w - col2_w

    c1_x = x + pad
    c2_x = x + col1_w + pad * 0.7
    c3_x = x + col1_w + col2_w + pad * 0.7

    c.setStrokeColor(colors.Color(225/255, 230/255, 226/255))
    c.setLineWidth(0.5)
    c.line(x + col1_w, y_top - bar_h, x + col1_w, note_y)
    c.line(x + col1_w + col2_w, y_top - bar_h, x + col1_w + col2_w, note_y)

    draw_botanical_icon(c, kind, x + col1_w / 2, body_top - 0.24 * inch, scale=0.95)
    draw_wrapped_block(c, intro, c1_x, body_top - 0.56 * inch, col1_w - pad * 1.6,
                       font="Times-Italic", size=7.3, leading=9.4, color=MUTED, max_lines=7)

    cy2 = body_top - 2
    c.setFont("Helvetica-Bold", 7.1)
    c.setFillColor(SAGE_DARK)
    c.drawString(c2_x, cy2, "Ingredients:")
    cy2 = draw_wrapped_block(c, ingred, c2_x, cy2 - 9.5, col2_w - pad * 1.4,
                             font="Helvetica", size=6.9, leading=8.8, color=INK, max_lines=4) - 3

    c.setFont("Helvetica-Bold", 7.1)
    c.setFillColor(SAGE_DARK)
    c.drawString(c2_x, cy2, "Recommended Use:")
    cy2 = draw_wrapped_block(c, rec_use, c2_x, cy2 - 9.5, col2_w - pad * 1.4,
                             font="Helvetica", size=6.9, leading=8.8, color=INK, max_lines=2) - 3

    c.setFont("Helvetica-Bold", 7.1)
    c.setFillColor(SAGE_DARK)
    c.drawString(c2_x, cy2, "Storage & Shelf Life:")
    draw_wrapped_block(c, storage, c2_x, cy2 - 9.5, col2_w - pad * 1.4,
                       font="Helvetica", size=6.9, leading=8.8, color=INK, max_lines=2)

    cy3 = body_top - 2
    c.setFont("Helvetica-Bold", 7.1)
    c.setFillColor(SAGE_DARK)
    c.drawString(c3_x, cy3, "Instructions:")
    draw_wrapped_block(c, instr, c3_x, cy3 - 10, col3_w - pad * 1.6,
                       font="Helvetica", size=6.9, leading=9.0, color=INK, max_lines=11)
    c.restoreState()

def build_interior(pdf_path):
    W, H = 8.5 * inch, 11.0 * inch
    c = canvas.Canvas(pdf_path, pagesize=(W, H))
    c.setTitle("The Herbal Apothecary Handbook")
    c.setAuthor("Md Moinul Islam")

    # Page 1: Title Page
    c.setStrokeColor(PLUM_DARK)
    c.setLineWidth(2.0)
    c.rect(0.55 * inch, 0.55 * inch, W - 1.10 * inch, H - 1.10 * inch)
    c.setStrokeColor(GOLD_SOFT)
    c.setLineWidth(0.8)
    c.rect(0.65 * inch, 0.65 * inch, W - 1.30 * inch, H - 1.30 * inch)

    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 9.5)
    c.drawCentredString(W / 2, 8.95 * inch, "I L L U S T R A T E D   B O T A N I C A L   E D I T I O N")

    c.setFillColor(PLUM_DARK)
    c.setFont("Times-Bold", 32)
    c.drawCentredString(W / 2, 8.20 * inch, "THE HERBAL")
    c.drawCentredString(W / 2, 7.72 * inch, "APOTHECARY HANDBOOK")

    c.setFillColor(MUTED)
    c.setFont("Times-Italic", 12.5)
    c.drawCentredString(W / 2, 7.22 * inch, "A Practical Guide to Preparing & Using Medicinal Plants at Home")
    c.drawCentredString(W / 2, 6.98 * inch, "Across Fourteen Core Pillars of Natural Wellness")

    draw_botanical_icon(c, "tincture", W / 2 - 0.8 * inch, 5.15 * inch, scale=2.1)
    draw_botanical_icon(c, "infusion", W / 2 + 0.8 * inch, 5.15 * inch, scale=2.1)

    c.setFillColor(PLUM_DARK)
    c.setFont("Times-Bold", 14)
    c.drawCentredString(W / 2, 2.35 * inch, "Md Moinul Islam")
    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString(W / 2, 2.05 * inch, "B O T A N I C A L   W E L L N E S S   P R E S S")
    c.showPage()

    # Page 2: Copyright & Disclaimer
    c.setFillColor(PLUM_DARK)
    c.setFont("Times-Bold", 11)
    c.drawString(0.85 * inch, 4.40 * inch, "THE HERBAL APOTHECARY HANDBOOK")
    c.setFillColor(INK)
    c.setFont("Times-Roman", 9.5)
    meta = [
        "Copyright © 2026 Md Moinul Islam. All Rights Reserved.",
        "No part of this publication may be reproduced, distributed, or transmitted in any form",
        "without prior written permission of the author.",
        "",
        "Educational & Informational Notice:",
        "The herbal preparations and traditional monographs presented in this book are intended",
        "solely for educational and historical reference. They are not intended to diagnose, treat,",
        "cure, or prevent any medical condition. Always consult a qualified healthcare professional",
        "before using herbs, particularly if pregnant, nursing, or taking prescription medications.",
        "",
        "First Illustrated Handbook Edition • Printed in the United States of America"
    ]
    my = 4.10 * inch
    for line in meta:
        c.drawString(0.85 * inch, my, line)
        my -= 0.22 * inch
    c.showPage()

    # Page 3: Welcome & Important Health Notice
    draw_page_header_footer(c, W, H, 3, "WELCOME & SAFETY")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 17)
    c.drawCentredString(W / 2, 9.95 * inch, "WELCOME TO")
    c.drawCentredString(W / 2, 9.68 * inch, "THE HERBAL APOTHECARY HANDBOOK")

    intro_txt = (
        "For generations, households have turned to culinary spices, garden blossoms, roots, and barks "
        "to craft simple, reliable preparations for everyday comfort. This handbook brings traditional "
        "herbal craft together with clear, modern organization—covering infusions, decoctions, tinctures, "
        "syrups, oxymels, infused oils, salves, and compresses across fourteen areas of wellness.\n\n"
        "Every formula in this volume is structured for practical home preparation, pairing clear measurements "
        "with step-by-step instructions, storage guidance, and essential safety precautions. Explore each section "
        "at your own pace and build a thoughtful, well-organized home apothecary."
    )
    draw_wrapped_block(c, intro_txt, 0.85 * inch, 9.25 * inch, W - 1.70 * inch,
                       font="Times-Roman", size=10.5, leading=15, color=INK)

    box_x, box_y, box_w, box_h = 0.85 * inch, 6.75 * inch, W - 1.70 * inch, 4.95 * inch
    c.setFillColor(SAGE_LIGHT)
    c.setStrokeColor(SAGE_DARK)
    c.setLineWidth(1.2)
    c.roundRect(box_x, box_y - box_h, box_w, box_h, 10, fill=1, stroke=1)

    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 11)
    c.drawCentredString(W / 2, box_y - 0.35 * inch, "•  IMPORTANT HEALTH NOTICE  •")

    notices = [
        "1. Read Every Formula Completely: Review all ingredients, preparation steps, and safety notes before measuring or preparing any botanical recipe.",
        "2. Consult a Qualified Practitioner: Always seek guidance from a licensed healthcare professional before using herbs if you are pregnant, nursing, taking medications, preparing for surgery, or managing a chronic condition.",
        "3. Infant Honey Precaution: Never feed raw honey or honey-containing syrups, elixirs, or oxymels to infants younger than 12 months of age.",
        "4. Food-Grade Menstruums Only: For internal tinctures and oxymels, use only food-grade alcohol, raw apple cider vinegar, or vegetable glycerin—never denatured or isopropyl alcohol.",
        "5. Start Gently & Observe: Introduce one new herb at a time in small amounts to observe how your body responds. Discontinue immediately if sensitivity occurs.",
        "6. Botanical Identification: Source dried herbs from reputable suppliers or positively verify wild plants using reliable botanical keys before harvesting."
    ]
    ny = box_y - 0.72 * inch
    for n in notices:
        ny = draw_wrapped_block(c, n, box_x + 0.25 * inch, ny, box_w - 0.50 * inch,
                                font="Times-Roman", size=10.0, leading=14, color=INK) - 0.14 * inch
    c.showPage()

    # Page 4: How to Use This Book
    draw_page_header_footer(c, W, H, 4, "HOW TO USE THIS BOOK")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 17)
    c.drawCentredString(W / 2, 9.95 * inch, "HOW TO USE THIS BOOK")

    cy = 9.48 * inch
    c.setFont("Helvetica-Bold", 9.5)
    c.setFillColor(SAGE_DARK)
    c.drawString(0.85 * inch, cy, "• FINDING THE RIGHT PREPARATION")
    cy = draw_wrapped_block(c,
        "1. Locate your wellness focus across the fourteen organized groups in the Master Index.\n"
        "2. Compare preparation types—choose quick teas for immediate comfort or tinctures for long shelf life.\n"
        "3. Start with single-herb or simple two-herb formulas before crafting multi-ingredient blends.",
        0.95 * inch, cy - 16, W - 1.90 * inch, font="Times-Roman", size=10.2, leading=14.5, color=INK) - 0.22 * inch

    c.setFont("Helvetica-Bold", 9.5)
    c.setFillColor(SAGE_DARK)
    c.drawString(0.85 * inch, cy, "• UNDERSTANDING EACH RECIPE CARD")
    cy -= 0.22 * inch

    rows = [
        ("Introduction", "A concise overview of the preparation type, botanical profile, and traditional role."),
        ("Ingredients", "Exact measurements of dried or fresh herbs, liquids, and natural carriers."),
        ("Instructions", "Clear, sequential steps for steeping, simmering, macerating, straining, and bottling."),
        ("Recommended Use", "Practical serving guidelines and traditional frequency of use."),
        ("Storage & Shelf Life", "Container recommendations and realistic freshness windows."),
        ("Safety Note", "Essential contraindications, allergy alerts, and responsible usage reminders.")
    ]
    row_h = 0.48 * inch
    tbl_w = W - 1.70 * inch
    col_l = 1.85 * inch
    for label, desc in rows:
        c.setFillColor(SAGE_HEADER)
        c.setStrokeColor(SAGE_DARK)
        c.setLineWidth(0.7)
        c.rect(0.85 * inch, cy - row_h, col_l, row_h, fill=1, stroke=1)
        c.setFillColor(colors.white)
        c.rect(0.85 * inch + col_l, cy - row_h, tbl_w - col_l, row_h, fill=1, stroke=1)

        c.setFillColor(SAGE_DARK)
        c.setFont("Helvetica-Bold", 8.8)
        c.drawCentredString(0.85 * inch + col_l / 2, cy - row_h / 2 - 3, label)
        draw_wrapped_block(c, desc, 0.85 * inch + col_l + 0.14 * inch, cy - 14, tbl_w - col_l - 0.28 * inch,
                           font="Times-Roman", size=9.6, leading=13, color=INK)
        cy -= row_h

    cy -= 0.30 * inch
    c.setFont("Helvetica-Bold", 9.5)
    c.setFillColor(SAGE_DARK)
    c.drawString(0.85 * inch, cy, "• BEFORE YOU BEGIN")
    cy -= 0.18 * inch
    c.setFillColor(SAGE_LIGHT)
    c.setStrokeColor(SAGE_DARK)
    c.roundRect(0.85 * inch, cy - 1.35 * inch, tbl_w, 1.35 * inch, 8, fill=1, stroke=1)
    draw_wrapped_block(c,
        "Sanitize all glass jars, droppers, funnels, and strainers with hot soapy water and allow them to air-dry completely "
        "before preparing any formula. Always label finished jars and dropper bottles with the recipe name, full ingredient list, "
        "preparation date, and recommended shelf life.",
        1.05 * inch, cy - 0.26 * inch, tbl_w - 0.40 * inch, font="Times-Roman", size=10.2, leading=14.5, color=INK)
    c.showPage()

    # Page 5: Getting Started
    draw_page_header_footer(c, W, H, 5, "APOTHECARY ESSENTIALS")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 17)
    c.drawCentredString(W / 2, 9.95 * inch, "GETTING STARTED WITH YOUR HOME APOTHECARY")

    tools = [
        ("1. Glass Mason Jars & Amber Dropper Bottles", "Wide-mouth pint and quart glass jars are ideal for macerating tinctures and infused oils, while dark amber or cobalt glass dropper bottles protect light-sensitive extracts."),
        ("2. Fine-Mesh Strainers & Unbleached Cheesecloth", "A stainless-steel fine-mesh sieve paired with layered organic muslin or cheesecloth ensures clear, sediment-free syrups, oils, and teas."),
        ("3. Digital Kitchen Scale & Measuring Spoons", "Weighing dried roots and leaves in grams or ounces guarantees consistent potency, especially when preparing ratio-based tinctures."),
        ("4. Double Boiler & Non-Reactive Saucepan", "Stainless-steel, glass, or enameled pots prevent metallic reactions with acidic vinegars and delicate botanicals. A double boiler gently melts beeswax without scorching."),
        ("5. Mortar & Pestle", "Crushing tough seeds (fennel, cardamom, fenugreek) and dried berries just before brewing unlocks aromatic essential oils."),
        ("6. Waterproof Labels & Permanent Marker", "Clear labeling keeps your home apothecary safe, organized, and easy to reference across seasons.")
    ]
    ty = 9.35 * inch
    for t_head, t_body in tools:
        c.setFillColor(SAGE_LIGHT)
        c.setStrokeColor(BORDER_GRAY)
        c.roundRect(0.85 * inch, ty - 1.12 * inch, W - 1.70 * inch, 1.12 * inch, 6, fill=1, stroke=1)
        c.setFillColor(PLUM_DARK)
        c.setFont("Times-Bold", 11.2)
        c.drawString(1.05 * inch, ty - 0.25 * inch, t_head)
        draw_wrapped_block(c, t_body, 1.05 * inch, ty - 0.48 * inch, W - 2.10 * inch,
                           font="Times-Roman", size=9.8, leading=13.5, color=INK)
        ty -= 1.28 * inch
    c.showPage()

    # Page 6: Master Index
    draw_page_header_footer(c, W, H, 6, "MASTER RECIPE INDEX")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 17)
    c.drawCentredString(W / 2, 9.95 * inch, "INDEX OF WELLNESS AREAS & PREPARATIONS")

    col_w = (W - 1.85 * inch) / 2
    iy_left = 9.45 * inch
    iy_right = 9.45 * inch
    start_recipe_page = 7

    for idx, (grp, cat_name, _, recipes) in enumerate(CATEGORIES):
        pg = start_recipe_page + idx
        is_left = idx < 7
        ix = 0.80 * inch if is_left else (0.80 * inch + col_w + 0.25 * inch)
        iy = iy_left if is_left else iy_right

        c.setFillColor(SAGE_HEADER)
        c.rect(ix, iy - 0.20 * inch, col_w, 0.20 * inch, fill=1, stroke=0)
        c.setFillColor(SAGE_DARK)
        c.setFont("Helvetica-Bold", 7.4)
        c.drawString(ix + 0.08 * inch, iy - 0.14 * inch, f"{grp} — {cat_name}")
        c.drawRightString(ix + col_w - 0.08 * inch, iy - 0.14 * inch, f"p. {pg}")
        iy -= 0.34 * inch

        for r_i, rec in enumerate(recipes):
            num_id = idx * 4 + r_i + 1
            c.setFillColor(INK)
            c.setFont("Times-Roman", 8.2)
            c.drawString(ix + 0.08 * inch, iy, f"{num_id:02d}. {rec[0]}")
            c.setFillColor(MUTED)
            c.drawRightString(ix + col_w - 0.08 * inch, iy, f"{pg}")
            iy -= 0.17 * inch
        iy -= 0.12 * inch

        if is_left:
            iy_left = iy
        else:
            iy_right = iy
    c.showPage()

    # Pages 7-20: 14 Wellness Category Spreads
    page_num = 7
    margin_x = 0.55 * inch
    gap_x = 0.16 * inch
    gap_y = 0.16 * inch
    card_w = (W - 2 * margin_x - gap_x) / 2
    grid_top = H - 0.92 * inch
    grid_bottom = 0.68 * inch
    card_h = (grid_top - grid_bottom - gap_y) / 2

    for cat_idx, (grp, cat_name, _, recipes) in enumerate(CATEGORIES):
        draw_page_header_footer(c, W, H, page_num, f"{grp} • {cat_name}")
        c.setFillColor(PLUM_DARK)
        c.roundRect(margin_x, H - 0.82 * inch, W - 2 * margin_x, 0.26 * inch, 4, fill=1, stroke=0)
        c.setFillColor(GOLD_BRIGHT)
        c.setFont("Helvetica-Bold", 8.5)
        c.drawCentredString(W / 2, H - 0.73 * inch, f"{grp}:  {cat_name}")

        positions = [
            (margin_x, grid_top),
            (margin_x + card_w + gap_x, grid_top),
            (margin_x, grid_top - card_h - gap_y),
            (margin_x + card_w + gap_x, grid_top - card_h - gap_y),
        ]
        for r_i, (cx_card, cy_card) in enumerate(positions):
            rec_num = cat_idx * 4 + r_i + 1
            draw_recipe_card(c, cx_card, cy_card, card_w, card_h, rec_num, recipes[r_i])

        c.showPage()
        page_num += 1

    # Page 21: Reference Chart
    draw_page_header_footer(c, W, H, page_num, "APOTHECARY REFERENCE CHART")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 17)
    c.drawCentredString(W / 2, 9.95 * inch, "BOTANICAL EXTRACTION & RATIO QUICK-REFERENCE")

    chart_rows = [
        ("Preparation Type", "Best Plant Parts", "Standard Ratio", "Extraction Time & Shelf Life"),
        ("Herbal Infusion", "Leaves, blossoms, soft aerial tops", "1 tbsp dried herb : 1 cup hot water", "Steep covered 10–15 min • Use within 24 hrs"),
        ("Herbal Decoction", "Roots, barks, tough seeds, berries", "1 tbsp dried root : 1.5 cups water", "Simmer covered 15–20 min • Fridge 48 hrs"),
        ("Folk Tincture", "Dried roots, leaves, berries, barks", "1 part herb : 5 parts 40–50% alcohol", "Macerate 4–6 weeks • Dark bottle 3–5 yrs"),
        ("Herbal Syrup", "Berries, aromatic roots, spices", "2 parts strong decoction : 1 part honey", "Simmer & blend warm • Fridge 6–8 weeks"),
        ("Herbal Oxymel", "Pungent roots, garlic, aromatic herbs", "Equal parts raw vinegar & raw honey", "Infuse 3 weeks • Cool pantry 6 months"),
        ("Infused Herbal Oil", "Dried calendula, arnica, plantain", "1 part dried herb : 3 parts carrier oil", "Warm bath 1 hr or solar 3 wks • 6–12 mos"),
        ("Botanical Salve", "Infused herbal oil + natural beeswax", "1 cup infused oil : 1 oz (28 g) beeswax", "Melt gently & pour • Cool tins 12 months")
    ]
    cy = 9.35 * inch
    col_widths = [1.45 * inch, 1.85 * inch, 1.95 * inch, 2.05 * inch]
    for r_idx, r_vals in enumerate(chart_rows):
        rh = 0.34 * inch if r_idx == 0 else 0.48 * inch
        rx = 0.60 * inch
        for c_idx, val in enumerate(r_vals):
            cw_cell = col_widths[c_idx]
            c.setFillColor(PLUM_DARK if r_idx == 0 else (SAGE_LIGHT if r_idx % 2 == 1 else colors.white))
            c.setStrokeColor(SAGE_DARK)
            c.rect(rx, cy - rh, cw_cell, rh, fill=1, stroke=1)
            if r_idx == 0:
                c.setFillColor(GOLD_BRIGHT)
                c.setFont("Helvetica-Bold", 8.0)
                c.drawString(rx + 0.08 * inch, cy - 0.21 * inch, val)
            else:
                draw_wrapped_block(c, val, rx + 0.08 * inch, cy - 0.16 * inch, cw_cell - 0.16 * inch,
                                   font="Helvetica-Bold" if c_idx == 0 else "Helvetica",
                                   size=7.6, leading=10, color=PLUM_DARK if c_idx == 0 else INK)
            rx += cw_cell
        cy -= rh

    cy -= 0.42 * inch
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 14)
    c.drawString(0.60 * inch, cy, "PERSONAL APOTHECARY BATCH LOG — PART I")
    cy -= 0.22 * inch
    c.setFont("Times-Italic", 9.5)
    c.setFillColor(MUTED)
    c.drawString(0.60 * inch, cy, "Record your homemade preparations, harvest sources, and batch dates below.")
    cy -= 0.34 * inch
    c.setStrokeColor(BORDER_GRAY)
    for _ in range(9):
        c.line(0.60 * inch, cy, W - 0.60 * inch, cy)
        cy -= 0.38 * inch
    c.showPage()
    page_num += 1

    # Pages 22-24: Apothecary Field Journal & Seasonal Calendar (Reaches exact 24 pages for KDP Paperback)
    for log_part in ["PART II", "PART III", "PART IV"]:
        draw_page_header_footer(c, W, H, page_num, "APOTHECARY FIELD JOURNAL")
        c.setFillColor(SAGE_DARK)
        c.setFont("Times-Bold", 16)
        c.drawString(0.60 * inch, 9.95 * inch, f"PERSONAL APOTHECARY BATCH LOG — {log_part}")
        c.setFont("Times-Italic", 9.8)
        c.setFillColor(MUTED)
        c.drawString(0.60 * inch, 9.68 * inch, "Formula Name  |  Botanical Ingredients  |  Preparation Date  |  Tasting & Efficacy Notes")

        jy = 9.25 * inch
        for entry in range(3):
            box_h = 2.65 * inch
            c.setFillColor(SAGE_LIGHT)
            c.setStrokeColor(BORDER_GRAY)
            c.roundRect(0.60 * inch, jy - box_h, W - 1.20 * inch, box_h, 6, fill=1, stroke=1)
            c.setFillColor(PLUM_DARK)
            c.setFont("Helvetica-Bold", 8.2)
            c.drawString(0.78 * inch, jy - 0.25 * inch, "Formula Title: ___________________________________________    Batch Date: ________________")
            c.setStrokeColor(BORDER_GRAY)
            for ln_i in range(5):
                ly = jy - 0.62 * inch - ln_i * 0.40 * inch
                c.line(0.78 * inch, ly, W - 0.78 * inch, ly)
            jy -= (box_h + 0.22 * inch)

        c.showPage()
        page_num += 1

    c.save()

def draw_botanical_cover_wreath(cov, fcx):
    cov.saveState()
    arch_w = 6.6 * inch
    arch_x = fcx - arch_w / 2
    cov.setStrokeColor(GOLD_BRIGHT)
    cov.setLineWidth(2.0)
    cov.rect(arch_x, 0.90 * inch, arch_w, 9.20 * inch, fill=0, stroke=1)
    cov.setLineWidth(0.75)
    cov.rect(arch_x + 0.10 * inch, 1.00 * inch, arch_w - 0.20 * inch, 9.00 * inch, fill=0, stroke=1)

    sun_y = 9.48 * inch
    cov.setFillColor(GOLD_BRIGHT)
    cov.circle(fcx, sun_y, 0.14 * inch, fill=1, stroke=0)
    for deg in range(0, 360, 20):
        rad = math.radians(deg)
        cov.line(fcx + math.cos(rad)*0.19*inch, sun_y + math.sin(rad)*0.19*inch,
                 fcx + math.cos(rad)*0.30*inch, sun_y + math.sin(rad)*0.30*inch)

    stems = [
        (-1.85, 1.15, -2.25, 4.45, colors.Color(156/255, 146/255, 206/255)),
        (-1.10, 1.15, -1.35, 3.85, colors.Color(216/255, 144/255, 168/255)),
        (-0.35, 1.15, -0.45, 4.20, colors.Color(238/255, 232/255, 210/255)),
        (0.45, 1.15, 0.55, 4.10, colors.Color(148/255, 178/255, 224/255)),
        (1.25, 1.15, 1.45, 3.65, colors.Color(232/255, 168/255, 178/255)),
        (1.95, 1.15, 2.30, 4.55, colors.Color(226/255, 194/255, 92/255)),
    ]
    for sx1, sy1, sx2, sy2, blossom_col in stems:
        x1, y1 = fcx + sx1 * inch, sy1 * inch
        x2, y2 = fcx + sx2 * inch, sy2 * inch
        cov.setStrokeColor(colors.Color(112/255, 148/255, 114/255))
        cov.setLineWidth(2.0)
        cov.line(x1, y1, x2, y2)

        for t in [0.30, 0.55, 0.78]:
            lx = x1 + (x2 - x1) * t
            ly = y1 + (y2 - y1) * t
            cov.setFillColor(colors.Color(94/255, 132/255, 98/255))
            cov.ellipse(lx - 0.24 * inch, ly - 0.06 * inch, lx, ly + 0.06 * inch, fill=1, stroke=0)
            cov.ellipse(lx, ly - 0.04 * inch, lx + 0.24 * inch, ly + 0.08 * inch, fill=1, stroke=0)

        cov.setFillColor(blossom_col)
        for deg in range(0, 360, 36):
            rad = math.radians(deg)
            cov.circle(x2 + math.cos(rad)*0.20*inch, y2 + math.sin(rad)*0.20*inch, 0.11*inch, fill=1, stroke=0)
        cov.setFillColor(GOLD_BRIGHT)
        cov.circle(x2, y2, 0.11 * inch, fill=1, stroke=0)

    cov.restoreState()

def build_cover(pdf_path, pages=24):
    spine = pages * 0.002252 * inch
    bleed = 0.125 * inch
    tw = 8.5 * inch
    CW = 2 * bleed + 2 * tw + spine
    CH = 11.25 * inch

    cov = canvas.Canvas(pdf_path, pagesize=(CW, CH))
    cov.setFillColor(PLUM_DARK)
    cov.rect(0, 0, CW, CH, fill=1, stroke=0)

    front_left = bleed + tw + spine
    fcx = front_left + tw / 2

    draw_botanical_cover_wreath(cov, fcx)

    cov.setFillColor(GOLD_BRIGHT)
    cov.setFont("Times-Roman", 15)
    cov.drawCentredString(fcx, 8.75 * inch, "THE")
    cov.setFont("Times-Bold", 38)
    cov.drawCentredString(fcx, 8.15 * inch, "HERBAL")
    cov.drawCentredString(fcx, 7.60 * inch, "APOTHECARY")
    cov.setFont("Times-Roman", 28)
    cov.drawCentredString(fcx, 7.12 * inch, "HANDBOOK")

    cov.setFillColor(colors.Color(235/255, 224/255, 200/255))
    cov.setFont("Times-Roman", 10.2)
    cov.drawCentredString(fcx, 6.52 * inch, "A PRACTICAL ILLUSTRATED GUIDE TO PREPARING")
    cov.drawCentredString(fcx, 6.32 * inch, "AND USING MEDICINAL PLANTS AT HOME")

    cov.setFillColor(GOLD_BRIGHT)
    cov.setFont("Times-Bold", 11)
    cov.drawCentredString(fcx, 1.32 * inch, "MD MOINUL ISLAM")

    bcx = bleed + tw / 2
    cov.setStrokeColor(GOLD_SOFT)
    cov.setLineWidth(1.0)
    cov.rect(bleed + 0.65 * inch, bleed + 0.75 * inch, tw - 1.30 * inch, 11.0 * inch - 1.50 * inch)

    cov.setFillColor(GOLD_BRIGHT)
    cov.setFont("Times-Bold", 18)
    cov.drawCentredString(bcx, 9.15 * inch, "REDISCOVER TRADITIONAL PLANT CRAFT")

    cov.setFillColor(colors.Color(235/255, 230/255, 222/255))
    cov.setFont("Times-Roman", 11.2)
    back_lines = [
        "Bring time-tested herbal wisdom into your modern home kitchen.",
        "This illustrated reference organizes 56 complete botanical formulas",
        "across fourteen essential areas of everyday wellness.",
        "",
        "Inside This Illustrated Handbook:",
        "• Herbal Teas, Decoctions, Tinctures, Syrups, Oxymels & Salves",
        "• Step-by-Step Measurements, Storage Guidance & Safety Notes",
        "• Home Apothecary Setup & Botanical Extraction Ratio Charts",
        "• Personal Batch Log for Recording Your Homemade Creations"
    ]
    by = 8.45 * inch
    for bl in back_lines:
        cov.drawCentredString(bcx, by, bl)
        by -= 0.34 * inch

    cov.setFillColor(GOLD_BRIGHT)
    cov.setFont("Times-Bold", 11)
    cov.drawCentredString(bcx, 4.35 * inch, "Written & Compiled by Md Moinul Islam")
    cov.save()

build_interior("output/The_Herbal_Apothecary_Handbook_Interior_24p.pdf")
build_cover("output/The_Herbal_Apothecary_Handbook_Cover_24p.pdf", 24)
print("24-Page KDP-Ready Herbal Apothecary Handbook generated successfully!")
