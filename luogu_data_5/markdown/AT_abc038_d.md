# AT_abc038_d [ABC038D] プレゼント

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc038_d

## 题目描述

高桥君需要准备一份礼物。礼物的内容已经确定，现在只需要准备一个用来装礼物的盒子。高桥君可以使用 $N$ 个盒子，第 $i$ 个盒子的尺寸为高 $h_i$ cm × 宽 $w_i$ cm。

高桥君认为，如果礼物能被装在更多层盒子里会更有趣，因此他打算尽可能多地将盒子套在一起，并把礼物放在最内层的盒子里。一个盒子只能被放入高和宽都严格大于它的盒子中。另外，每个盒子最多只能再套一个盒子。

请你求出，最多可以将多少个盒子套在一起来装礼物。

## 输入格式

输入以如下格式从标准输入读入。

> $N$  
> $w_1$ $h_1$  
> $w_2$ $h_2$  
> $\vdots$  
> $w_N$ $h_N$

## 输出格式

请输出能用来包裹礼物的盒子的最大层数，输出一个整数。

## 样例

### 样例输入 #1

```text
3
3 3
1 1
2 2
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
2
4 5
4 3
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
4
2 5
3 3
4 5
6 6
```

### 样例输出 #3

```text
3
```

### 样例输入 #4

```text
5
8 8
5 3
2 2
4 2
2 1
```

### 样例输出 #4

```text
4
```

## 提示

## 限制条件

- $1 \leq N \leq 10^5$
- $1 \leq h_i \leq 10^5$
- $1 \leq w_i \leq 10^5$

## 部分得分

- 如果能通过所有 $N \leq 1,000$ 的测试用例，可以获得 $30$ 分。

## 样例解释 1

可以依次用第 $1$、$3$、$2$ 个盒子从外到内包裹礼物。

## 样例解释 2

注意，盒子不能旋转 $90$ 度。另外，不能将高或宽相等的盒子套在一起。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 AT1903 【プレゼント】

- 作者：Сталин（UID 120905）
- 发布时间：2019-10-31 15:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xnr8m956

~~纪念一下这道有坑的题 调了几个小时~~

~~感觉我的做法有点奇技淫巧的味道QAQ~~

1. 先把盒子**按宽**排一遍序 然后记录下每个盒子**原来(读入时的)位置 在宽升序的情况下**排名第几(ys) 

因为后面还要**按长**排一遍序，两次排序后**只有p(原位置)可以记录且保持不变**

2. 用**树状数组维护已找到答案最大值，下标是按宽排序处理后的数组(ys)** 

3. 按长再排一遍序 保证当前数组按长升序 寻找时 **先找回在按宽排序(ys)里面的排名 再在树状数组里找最大的继承**

当然，还有很多细节(坑！！！)，都在代码里面啦

UPD:其实这题就是最长（严格）上升子序列啦QAQ我撒了……

code:

```cpp
#include<cstdio>
#include<cstring>
#include<algorithm>
#define ri register int
#include<queue>
using namespace std;
inline int mymax(ri x,ri y){return x>y?x:y;}
inline int mymin(ri x,ri y){return x<y?x:y;}
struct node
{
    int x,y,p;
}a[110000];

struct myqueue
{
    int x,p,c;
}stack[110000]; int top;

inline bool cmp(node n1,node n2)
{//注意符号 cmp是按长(输入的第一个)优先排序的 
    if(n1.x==n2.x)return n1.y<n2.y;
    return n1.x<n2.x;
}
inline bool mmp(node n1,node n2)
{//按宽优先排序的 由于要避免宽度相等时重复计算，故此时第二优先字长按降序排 让先出现的排在后面，后出现的排在前面，就可以避免（y相同时）后出现的继承前面出现的
    if(n1.y==n2.y)return n1.x>n2.x;
    return n1.y<n2.y;
}
int n;
int ys[110000];

int f[110000];//树状数组 f[i]记录宽度<=a[i].x的盒子中最多能放几个盒子 
inline int lowbit(ri x){return x&-x;}//树状数组 

inline int ask(ri x)
{
    ri maxn=0,p=ys[ a[x].p ];
    for(int i=p;i;i-=lowbit(i))maxn=mymax(maxn,f[i]);
    return maxn;
}

inline void add(ri x,ri c)
{
    ri p=ys[ a[x].p ];
    for(int i=p;i<=n;i+=lowbit(i))f[i]=mymax(f[i],c);
}

int main()
{
    scanf("%d",&n);
    for(int i=1;i<=n;i++)
    {
        scanf("%d%d",&a[i].x,&a[i].y);
        a[i].p=i;
    }

    sort(a+1,a+n+1,mmp);
    for(int i=1;i<=n;i++)
    {
        ys[ a[i].p ]=i;
    }

    sort(a+1,a+n+1,cmp); int ans=0;
    for(int i=1;i<=n;i++)
    {
        while( top && a[ stack[top].p ].x<a[i].x )//当有很多个长相等的箱子时，加入备选栈 因为长或宽相等都不能套进
        {
            add(stack[top].p,stack[top].c);
            top--;
        }
        int c=ask(i)+1; ans=mymax(ans,c);
        top++; stack[top].x=a[i].y; stack[top].p=i; stack[top].c=c;
    }
    printf("%d\n",ans);
    return 0;
}
```

---

