# 这是一个基于pygame的游戏
import sys#导入sys模块以便退出程序
import pygame#导入pygame获得所需要的功能
from settings import Settings#模块化,Python 的每个 .py 文件都是一个独立的命名空间
from ship import Ship

#游戏名为外星人入侵
def run_game():
    #初始化pygame
    pygame.init()

    #创建一个Settings实例,存储在变量ai_settings中
    ai_settings=Settings()
    #设置显示窗口的大小
    screen=pygame.display.set_mode(
        (ai_settings.screen_width,ai_settings.screen_height)
    )#display是pygame的显示模块,set_mode()方法创建一个窗口,传入一个元组作为参数，指定窗口的宽度和高度
    #元组的第一个值是宽度，第二个值是高度,单位为像素,元组是不可变的列表
    #screen是一个surface对象,surface是屏幕的一部分,在屏幕上显示,游戏中任何一个元素都是一个surface对象,
    #display.set_mode()方法返回的surface对象代表整个游戏窗口,我们激活动画循环,每次都重新绘制屏幕
    pygame.display.set_caption("Alien Invasion")#设置窗口标题

    #创建一个飞船
    ship = Ship(screen)#组合,创建对象依赖于surface对象


    #设置背景色
    bg_color=(230,230,230)#背景颜色只需设定一次,在进入循环之前设定即可
    #但在游戏主循环里需要不断刷新屏幕为这个颜色
    #颜色由RGB指定,目前是一个浅灰色,

    #开始游戏的主循环
    while True:#无限循环，直到用户退出游戏

        #监视鼠标和键盘事件
        for event in pygame.event.get():#pygame.event.get()获取事件队列中的所有事件
            #队列是一个先进先出的数据结构,事件是用户与游戏交互的动作,如按键、鼠标移动等
            #所有的事件都会促使for循环运行
            if event.type==pygame.QUIT:
                sys.exit()#如果事件类型是QUIT,调用sys.exit()退出程序
        #每次循环时都重绘屏幕
        screen.fill(ai_settings.bg_color)#对screen调用fill()用背景色填充整个屏幕

        ship.blitme()#把飞船绘制到屏幕上,确保它在背景前面

        #让最近绘制的屏幕可见
        pygame.display.flip()

#调用run_game函数，开始游戏
run_game()
#第一次运行结果,成功运行,弹出一个显示窗口是一个黑色的背景
#第二次运行结果,成功运行,背景颜色为灰色
#第三次运行结果,加入了Settings类,通过类属性来设置函数参数,运行成功,背景颜色为浅灰色




