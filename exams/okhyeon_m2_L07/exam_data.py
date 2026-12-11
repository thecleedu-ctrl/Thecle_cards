# 옥현중 2학년 Lesson 7 New Words 영영풀이 시험 — 단일 출처 데이터
# 영영풀이·예문은 원장님이 주신 'Lesson 7. New Words 영영 풀이' 프린트에서 그대로 옮겼다(원문불변).

META = {
    "school": "옥현중학교",
    "grade": "2학년",
    "subject": "영어",
    "title": "Lesson 7 New Words 영영풀이 평가",
    "time": "25분",
    "total": 100,
}

# 원문 프린트: 단어 -> (뜻, 영영풀이, 예문)
SOURCE = {
    "altar": ("제단", "a type of table used in ceremonies", "The altar was beautifully decorated for the wedding."),
    "burn": ("태우다", "to destroy, damage, injure or kill somebody or something by fire", "Lisa burned her old letters."),
    "celebrate": ("축하하다, 기념하다", "to show that a day or an event is important by doing something special", "We will celebrate her birthday with a big party."),
    "costume": ("의상, 복장", "the clothes worn by actors in a play or film, or worn by somebody to make them look like somebody or something else", "I will wear a prince costume for the Halloween party."),
    "decorate": ("장식하다, 꾸미다", "to make something look more attractive by putting things on it", "Mom decorated the living room with flowers."),
    "fireworks": ("불꽃놀이", "the pattern of colorful explosions in the air planned as a show", "What time do the fireworks start?"),
    "giant": ("거대한", "very large", "The giant tree stands in the middle of the park."),
    "matter": ("중요하다", "to be important", "The safety of the workers really matters to the company."),
    "parade": ("퍼레이드, 행진", "a line of people or vehicles moving together through a public place in order to celebrate an important day or event", "The children waved their hands when the parade went by their house."),
    "participate": ("참여하다", "to take part in or become involved in an activity", "Did you decide to participate in the dance contest?"),
    "pole": ("기둥, 막대기", "a long, thin stick of wood or metal that is often used to support something", "We used a pole to get the ball from the tree."),
    "possible": ("가능한", "able to be done or achieved", "There are some possible solutions to the problem."),
    "puzzle": ("퍼즐", "a game or problem that you have to think about carefully to solve", "I enjoy solving a puzzle in my free time."),
    "recipe": ("요리법", "directions for cooking food", "She followed the recipe carefully to make the soup."),
    "reindeer": ("순록", "a type of deer that lives in the northern parts of Europe, Asia, and North America", "Santa's reindeer are famous for their names like Rudolph."),
    "skeleton": ("해골", "the structure of bones that support the body of a person or an animal", "I saw the skeleton of a dinosaur in the museum."),
    "statue": ("조각상", "a large art object of a person or an animal that is made from a hard material like stone or metal", "Many people visit the city to see the famous statue."),
    "symbolize": ("상징하다", "to represent something", "Red roses often symbolize love."),
    "take place": ("개최되다, 열리다", "to happen", "The concert will take place in a big stadium."),
}

# 선택형: 영영풀이 -> 알맞은 단어 (각 4점)
MC = [
    ("altar",      ["pole", "puzzle", "altar", "statue", "parade"]),
    ("decorate",   ["decorate", "celebrate", "burn", "symbolize", "matter"]),
    ("giant",      ["possible", "statue", "pole", "giant", "altar"]),
    ("take place", ["matter", "symbolize", "take place", "decorate", "celebrate"]),
    ("pole",       ["altar", "pole", "parade", "puzzle", "statue"]),
    ("celebrate",  ["burn", "decorate", "matter", "take place", "celebrate"]),
    ("puzzle",     ["puzzle", "parade", "possible", "statue", "giant"]),
    ("matter",     ["symbolize", "matter", "burn", "celebrate", "take place"]),
    ("parade",     ["statue", "altar", "puzzle", "pole", "parade"]),
    ("possible",   ["giant", "possible", "altar", "pole", "puzzle"]),
    ("statue",     ["pole", "parade", "altar", "statue", "puzzle"]),
    ("symbolize",  ["celebrate", "matter", "decorate", "symbolize", "burn"]),
    ("burn",       ["burn", "take place", "symbolize", "matter", "decorate"]),
]
MC_POINTS = 4

# 오답 근거(품사·핵심어로 걸러지는 이유) — 해설용
MC_WHY = {
    "altar": "ceremonies(의식)에서 쓰는 table(탁자)이므로 altar(제단). pole은 막대기, puzzle은 퍼즐, statue는 조각상, parade는 행진이라 '탁자'와 맞지 않는다.",
    "decorate": "'to make something look more attractive(더 매력적으로 보이게 만들다)'와 'putting things on it(무언가를 올려서)'이 핵심. celebrate는 특별한 일을 해서 날을 기념하는 것, burn은 불로 태우는 것, symbolize는 상징하는 것, matter는 중요한 것이라 맞지 않는다.",
    "giant": "'very large'는 형용사 풀이. 보기 중 '매우 큰'은 giant뿐. possible은 '가능한'이고, statue·pole·altar는 명사라 형용사 풀이와 맞지 않는다.",
    "take place": "'to happen(일어나다)' = take place(열리다, 개최되다). matter는 중요하다, symbolize는 상징하다, decorate는 장식하다, celebrate는 기념하다이다.",
    "pole": "'long, thin stick(길고 가는 막대)'와 'support something(무언가를 받치다)'가 핵심. altar는 탁자, parade는 행렬, puzzle은 게임, statue는 조각상이다. statue도 metal로 만들 수 있지만 '사람이나 동물 모양의 큰 예술품'이라 '가는 막대'가 아니다.",
    "celebrate": "'show that a day or an event is important(날이나 행사가 중요하다는 것을 보여 주다)'와 'by doing something special(특별한 것을 해서)'이 핵심. matter도 important와 관련이 있지만 matter 자체가 '중요하다'라는 뜻이라, '특별한 것을 해서 보여 준다'는 부분이 맞지 않는다.",
    "puzzle": "'a game or problem(게임이나 문제)'과 'think about carefully to solve(풀려면 잘 생각해야 하는)'이 핵심. parade는 행진, possible은 가능한, statue는 조각상, giant는 거대한이다.",
    "matter": "'to be important(중요하다)' = matter. symbolize는 상징하다, burn은 태우다, celebrate는 기념하다(중요한 날을 특별한 일로 보여 주는 것), take place는 열리다이다.",
    "parade": "'a line of people or vehicles moving together(함께 움직이는 사람·차량의 줄)'와 'through a public place(공공장소를 지나)'가 핵심. statue·altar·puzzle·pole은 움직이는 줄이 아니다.",
    "possible": "'able to be done or achieved(해낼 수 있는)'는 형용사 풀이 = possible. giant는 '매우 큰'이고, altar·pole·puzzle은 명사다.",
    "statue": "'a large art object of a person or an animal(사람이나 동물을 나타낸 큰 예술품)'과 'made from stone or metal(돌이나 금속으로 만든)'이 핵심. pole도 metal로 만들지만 가는 막대이고 예술품이 아니다. parade·altar·puzzle도 맞지 않는다.",
    "symbolize": "'to represent something(무언가를 나타내다)' = symbolize. celebrate는 기념하다, matter는 중요하다, decorate는 장식하다, burn은 태우다이다.",
    "burn": "'destroy, damage, injure or kill ... by fire(불로 파괴하거나 다치게 하다)'가 핵심 = burn. take place는 열리다, symbolize는 상징하다, matter는 중요하다, decorate는 장식하다이다.",
}

# 서술형 A: 영영풀이 + 예문 빈칸 + 첫 글자 -> 단어 쓰기 (각 8점)
SA_WORD = ["costume", "recipe", "reindeer", "skeleton"]
# 서술형 B: 단어의 영영풀이 빈칸 2개 완성 (빈칸당 4점)
SA_DEF = [
    ("fireworks",   [("explosions", "e"), ("air", "a")]),
    ("participate", [("involved", "i"), ("activity", "a")]),
]
SA_POINTS = 8
