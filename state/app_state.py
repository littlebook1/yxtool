import json
from state.skill_config import skillState


class filePathState(object):
    mLastPath = './'


class xlsxTagState(object):
    mXlsxDir = ''
    mFileList = []


class cleanTagState(object):
    mDataForm = 'ner'
    mDataPath = ''
    mData = []
    mErrorData = []
    mLabel = 'category'

    @classmethod
    def getSkillDict(cls):
        return {
            skill: {slot: set() for slot in slots['ner']}
            for skill, slots in skillState.mSkillDict.items()
        }


class cleanEntityEmoji(object):
    mDataPath = ''
    mDataLength = 0
    mErrorIdxListIdx = 0
    mErrorIdxList = []


class addNoEntity(object):
    mTrainPath = ''
    mTestPath = ''


class addSen(object):
    mResult = []
    mTest = []
    mSentAdd = []
    mTrainPath = ''
    mTrain = []
    mTrainAddSen = []


class transRoute(object):
    mOriData = []
    mOriEntity = []
    mOriIntent = []
    mTransResult = []
    mResMappingFirst = {}
    mTransMapping1Result = []
    mTransMapping1Ner = []
    mTransMapping1Intent = []
    mTransMapping1Antitrans = []
    mTransMapping1AntitransAgreement = []
    mResMappingSecond = {}
    mTransMapping1AntitransAgreementMapping2 = []
    mResMappingThird = {}
    mTransMapping1AntitransAgreementMapping2Mapping3 = []
    mTransMapping1OriMapping3 = []
    mTransMapping1IntentAgreement = []
    mMulti2CN = 1


class transDlg(object):
    mTestDataDir = ''
    mTestData = []
    mChatData = []
    mResMappingFirst = {}
    mResMappingSecond = {}
    mResMappingThird = {}
    # 非闲聊
    moriData = []
    moriEntity = []
    moriIntent = []
    mtransList = []
    mtransMap1 = []
    mtransMap1Entity = []
    mtransMap1Intent = []
    murlList = []
    mtransMap1Map2 = []
    moriEntityMap3 = []
    mtransEntityMap3 = []
    mtransIntentStandard = []
    mentityResult = []
    mintentResult = []
    multDict = None

    @classmethod
    def loadMultDict(cls):
        if cls.multDict is None:
            with open('mult.json', 'r', encoding='utf-8-sig') as f:
                cls.multDict = json.load(f)


class reply(object):
    mTemplateDict = {}
    mTestData = []
    mReply = []


class skin(object):
    ifPure = False
    mSeries = '默认'
    path = ':/yx/source/'
    mName = '多语种'
    if ifPure:
        mSeriesDict = {
            '默认': ['多语种'],
        }
        mNameDict = {'多语种': {'image': [path + '皮肤-默认-多语种-左下', path + '皮肤-默认-多语种-右上'], 'song': [], 'name': []}}
    else:
        mSeriesDict = {
            '默认': ['多语种', 'bilibili', '英雄联盟', '哈尔滨'],
            '电视剧': ['大陆', '台湾'],
            '动漫': ['国漫', '日漫'],
        }
        mNameDict = {'多语种': {'image': [path + '皮肤-默认-多语种-左下', path + '皮肤-默认-多语种-右上'], 'song': [], 'name': []},
                     '英雄联盟': {'image': [path + '皮肤-默认-英雄联盟-左下', path + '皮肤-默认-英雄联盟-右上'], 'song': [], 'name': []},
                     'bilibili': {'image': [path + '皮肤-默认-bilibili-左下', path + '皮肤-默认-bilibili-右上'], 'song': [],
                                  'name': []},
                     '哈尔滨': {'image': [path + '皮肤-默认-哈尔滨-左下', path + '皮肤-默认-哈尔滨-右上'], 'song': [], 'name': []},
                     '大陆': {'image': [path + '皮肤-电视剧-大陆-左下', path + '皮肤-电视剧-大陆-右上'],
                            'song': ['ALifelongJourney-ALifelongJourney', 'RESET-myonly', 'RESET-Cannon',
                                     'ShiningForOneThing-GoodBye', 'ShiningForOneThing-Cold', 'TheCrackOfDawn-Sink',
                                     'YouAreMyHero-BecauseOfYou', 'YouAreMyHero-Accident', 'TheBadKids-LittleWhiteBoat',
                                     'IWillFindYouABetterHome-ShowCase', 'EmpressesInThePalace-BeautyRobbery',
                                     'TheHoneySankLikeFrost-NotDyed', 'TheHoneySankLikeFrost-LeftHandRefersToTheMoon',
                                     'TheStoryOfMingLan-DoYouKnow', 'EternalLove-BeDoomed', 'GoGoSquid-Nobody',
                                     'Laugh-O-Grams-TimeTravel', 'OdeToJoy-CurryCurry', 'WithYou-ToHeart',
                                     'TheJourneyOfFlower-AnnualRing', 'ALoveSoBeautiful-HowMuchILikeYouYouWillKnow',
                                     'LOVEO2O-ASingleSmileWouldOverthrowACity', 'iPartment-MyFutureStyle',
                                     'iPartment-BetweenTheRainbow', 'ChinesePaladin-JuneRain',
                                     'ChinesePaladin-ItsAlwaysQuiet', 'ChinesePaladin-Favor',
                                     'ChinesePaladin-ForgetTime',
                                     'EmperorHanwu-Wait', 'YoungJusticeBao-AsLongAsYou',
                                     'DwellingNarrowness-IWantToTellYouOutLoud', 'NakedWedding-CantWaitForLove',
                                     'Struggle-Left', 'LoveThroughTimeAndSpace-TooMuch',
                                     'TheEighteenYearOldSky-RedStone',
                                     'RushToTheDeadSummer-LightChaser', 'GoLalaGo-DesertIsland', 'GoLalaGo-Lie',
                                     'GoLalaGo-JustOneSong', 'TheSwordAndTheBrocade-Together', 'YesBoss-IStillMissHim',
                                     'YesBoss-Fruitless', 'YesBoss-AboutYouth', 'YesBoss-IReallyWantToLoveHim',
                                     'YesBoss-TenYears',
                                     'DiorsMan-ThatSilkAlsoHasSpring', 'DiorsMan-LiuHaHaAndMrDa',
                                     'RomanceInTheRain-RomanceInTheRain', 'RomanceInTheRain-DepartingStation',
                                     'RomanceInTheRain-Jambalaya', 'PrincessOfPearl-When',
                                     'PrincessOfPearl-RainButterfly',
                                     'PrincessOfPearl-How', 'LetGetMarried-FinallyIGetYou',
                                     'LetGetMarried-WeSeemToHaveMetSomewhere', 'HoneyBeeMan-AccompanyYouToTheEnd'],
                            'name': ['人世间-人世间', 'My Only-开端', '卡农-开端', 'GoodBye-一闪一闪亮星星', 'Cold-一闪一闪亮星星', '陷-江照黎明', '因为有你-你是我的城池营垒',
                                     '意外-你是我的城池营垒', '小白船-隐秘的角落', '橱窗-安家',
                                     '红颜劫-甄嬛传', '不染-香蜜沉沉烬如霜', '左手指月-香蜜沉沉烬如霜', '知否知否-知否知否应是绿肥红瘦', '凉凉-三生三世十里桃花',
                                     '无名之辈-亲爱的，热爱的', '时光慢旅-小欢喜', '咖喱咖喱-欢乐颂2', '耿耿于怀-最好的我们', '年轮-花千骨',
                                     '我多喜欢你，你会知道-致我们单纯的小美好', '一笑倾城-微微一笑很倾城', '我的未来式-爱情公寓', '虹之间-爱情公寓',
                                     '六月的雨-仙剑奇侠传1', '一直很安静-仙剑奇侠传1', '偏爱-仙剑奇侠传3', '忘记时间-仙剑奇侠传3', '等待-汉武大帝', '只要有你-少年包青天',
                                     '我想大声告诉你-蜗居', '等不到的爱-裸婚时代', '左边-奋斗', '太多-穿越时空的爱恋', '红色石头-十八岁的天空',
                                     '追光者-夏至未至', '两个人的荒岛-杜拉拉升职记', '说谎-杜拉拉升职记', '只需要一首歌-杜拉拉升职记', '要一起-锦心似玉',
                                     '我还想她-报告老板！', '无果-报告老板！', '关于青春-报告老板！', '我很想爱他-报告老板！', '十年-报告老板！', '那丝也有春天-屌丝男士',
                                     '刘哈哈与大先生-屌丝男士', '情深深雨濛濛-情深深雨濛濛', '离别的车站-情深深雨濛濛', '小冤家-情深深雨濛濛', '当-还珠格格1', '雨蝶-还珠格格1', '奈何-还珠格格3',
                                     '终于等到你-咱们结婚吧', '我们好像在哪儿见过-咱们结婚吧', '陪你走到底-我爱男闺蜜']},
                     '台湾': {'image': [path + '皮肤-电视剧-台湾-左下', path + '皮肤-电视剧-台湾-右上'],
                            'song': ['MeteorGarden-MeteorShower', 'MeteorGarden-OfUnwillingness',
                                     'StarAppleParadise-SakuraGrass', 'HANAZAKARINO-KIMITACHIHE-How',
                                     'HANAZAKARINO-KIMITACHIHE-ExclusiveAngel',
                                     'HANAZAKARINO-KIMITACHIHE-ILoveYouVeryMuch',
                                     'DevilBesideYou-Ambiguous', 'MyLuckyStar-OurRemembrance',
                                     'HoopingDulcinea-HowAreYouDoingLately', 'DefeatedQueen-NoIf',
                                     'DefeatedQueen-LoveSong', 'DolphinBayLovers-LostBeauty',
                                     'ItStartedWithAKiss-Prank', 'ItStartedWithAKiss-Meet',
                                     'ItStartedWithAKiss-ALittleCloser', 'FatedToLoveYou-NinetyNineTimesILovedHim',
                                     'FatedToLoveYou-VSMiffyMelody'],
                            'name': ['流星雨-流星花园', '情非得已-流星花园', '樱花草-星苹果乐园', '怎么办-花样少男少女', '专属天使-花样少男少女', '超喜欢你-花样少男少女',
                                     '暧昧-恶魔在身边', '我们的纪念-放羊的星星', '最近还好吗-斗牛要不要', '没有如果-败犬女王', '情歌-败犬女王',
                                     '遗失的美好-海豚湾恋人', '恶作剧-恶作剧之吻', '遇到-恶作剧之吻', '靠近一点点-恶作剧之吻', '九十九次我爱他-命中注定我爱你',
                                     '心愿便利贴-命中注定我爱你']},
                     '国漫': {'image': [path + '皮肤-动漫-国漫-左下', path + '皮肤-动漫-国漫-右上'],
                            'song': ['TheRabbit-ProudYouth'],
                            'name': ['骄傲的少年-那年那兔那些事']},
                     '日漫': {'image': [path + '皮肤-动漫-日漫-左下', path + '皮肤-动漫-日漫-右上'],
                            'song': ['Digimon-ButterFly', 'Digimon-BraveHeart', 'Digimon-IWish', 'Digimon-KeepOn',
                                     'SlumDunk-IWantToSayILoveYouLoudly', 'SlumDunk-JustStaringAtYou',
                                     'SlumDunk-UntilTheEndOfTheWorld', 'DragonBall-IncredibleCosmicDemon',
                                     'DragonBall-ToYourRomantic',
                                     'DragonBall-GraduallyAttractedToYou', 'Tiga-TakeMeHigher',
                                     'Tiga-MiracleReappearance',
                                     'Tiga-AltmanForever'],
                            'name': ['Butterfly-数码宝贝', 'Brave Heart-数码宝贝', 'I Wish-数码宝贝', 'Keep On-数码宝贝',
                                     '好想大声说爱你-灌篮高手',
                                     '只凝视着你-灌篮高手', '直到世界尽头-灌篮高手',
                                     '不可思议宇宙魔神-龙珠', '献给你的罗曼蒂克-龙珠', '渐渐被你吸引-龙珠GT', 'Take Me Higher-迪迦奥特曼', '奇迹再现-迪迦奥特曼',
                                     '永远的奥特曼-迪迦奥特曼']},
                     }
    mSongIdx = 0
    mVoice = 0.5
    mSongLength = 0
    mPlayMode = 'loop'
    mRunning = True
    mPlayed = set()
