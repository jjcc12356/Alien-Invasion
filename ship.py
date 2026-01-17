import pygame

class Ship():

    def __init__(self,screen):#这就是python里的构造函数
        #显示的self实例引用,相当于 this 指针,Python 要求在定义实例方法时必须显式传入 self 作为第一个参数。
        """初始化飞船并设置其初始位置"""
        self.screen=screen#Python 不需要提前在类定义顶部声明变量类型或名称，赋值即创建。通过self.xxx=..动态绑定实现属性声明和赋值

        #加载飞船图像并获取其外接矩形
        self.image=pygame.image.load('images/ship1.bmp')
        #我们调用的pygame.image.load()同样也返回一个surface对象
        self.rect=self.image.get_rect()#获取图像(surface)的外接矩形,对外接矩形做处理
        #rect是surface的一个属性,可以设置rect的矩形四角和中形位置的x,y坐标来指定矩形的位置
        self.screen_rect=screen.get_rect()#获取屏幕的矩形

        #要想让游戏元素居中,就要将其rect的center或centerx或centery
        #要想让其与边缘对齐,可以使用top,bottom,left或者right
        #要想调整元素的水平或垂直位置,可以调整x,y属性(矩形的左上角坐标)

        #将每艘新飞船放置在屏幕的下方中央

        self.rect.centerx=self.screen_rect.centerx
        self.rect.bottom=self.screen_rect.bottom

    def blitme(self):
        """在指定位置上绘制飞船"""
        self.screen.blit(self.image,self.rect)#根据self.rect指定的位置将图形绘制到屏幕上

