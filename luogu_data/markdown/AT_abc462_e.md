# AT_abc462_e [ABC462E] Alternating Costs

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 贪心, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc462_e

## 题目描述

给定正整数 $A,B,X,Y$。

你在一个二维坐标系中。初始时，你在 $(0,0)$ 位置。

你可以进行如下操作任意多次（包括零次）：

+ 若这是第 $k$ 次操作，$k$ 为奇数时：

  + 花费 $A$ 的代价在 $x$ 轴方向移动一格。
 
  + 花费 $B$ 的代价在 $y$ 轴方向移动一格。
 
+ $k$ 为偶数时：

  + 花费 $B$ 的代价在 $x$ 轴方向移动一格。
 
  + 花费 $A$ 的代价在 $y$ 轴方向移动一格。

找出从 $(0,0)$ 前往 $(X,Y)$ 的最小代价。

有 $T$ 组数据需要你解决。

## 输入格式

输入共 $T$ 组数据，每组数据四个整数 $A,B,X,Y$，组间以换行分隔。

## 输出格式

对每组数据输出答案，以换行分隔。

## 样例

### 样例输入 #1

```text
5
1 2 -1 2
8 5 0 0
7 13 9 4
1 1 0 100
31 9 -74 -60
```

### 样例输出 #1

```text
4
0
103
100
1332
```

## 提示

### 样例 1 解释

最小花费为 $4$。以下是一种移动方式：

+ 从 $(0,0)$ 前往 $(-1,0)$，花费 $1$。

+ 从 $(-1,0)$ 前往 $(-1,1)$，花费 $1$。

+ 从 $(-1,0)$ 前往 $(-1,2)$，花费 $2$。

容易证明，不存在花费少于 $4$ 的方案。

### 数据范围

- $ 1\le T\le 2\times 10^5 $
  
- $ 1\le A,B\le 10^9 $
  
- $ -10^9\le X,Y\le 10^9 $
  
- 所有输入均为整数。

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：AT_abc462_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-06-14 21:44
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/bjgjvecs

我吃了两发罚时，快来踩爆我！

我两发罚时都是用同一个小样例摇出来的，第二发的时候其实小样例没改对就交了，快来踩爆我！！！

---

我不喜欢构造。

首先让 $x = |x|$ 且 $y = |y|$，因为这个正负号是不影响的，这样做的效果与原来的效果一模一样，答案也不会有区别。

首先要发现，三次 $A$ 的效果可以等价于一次 $B$，三次 $B$ 的效果也可以等价于一次 $A$，所以先让 $B \gets \min(B,3A) , A \gets \min(A,3B)$。

接着是具体构造，不走重复路，先交叉走到 $(\min(x,y),\min(x,y))$。

交叉走肯定选较优的方案，消耗 $2 \min(A,B) \min(x,y)$ 的代价。

交叉走后，要朝着一个方向不断走以达到 $(x,y)$ 位置，此时判一下是 $x$ 还是 $y$，对 $A$ 和 $B$ 分别算个数，求和即可。

::::success[code && [submission](https://atcoder.jp/contests/abc462/submissions/76693112)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
LL T,A,B,x,y,Ans;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}

int main(){
    T=read();
    while(T--){
        A=read(),B=read();
        x=read(),y=read();
        x=abs(x),y=abs(y);
        A=min(A,B*3),B=min(B,A*3);
        Ans=min(x,y)*min(A,B)*2;
        LL d=abs(x-y);
        if(x<y)Ans+=(d+1)/2*B+d/2*A;
        else Ans+=(d+1)/2*A+d/2*B;
        cout<<Ans<<"\n";
    }
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc462_e [ABC462E] Alternating Costs

- 作者：zxh_qwq（UID 919709）
- 发布时间：2026-06-18 08:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/25n65it3

### AT_abc462_e 题解

#### 前言

退役前想要 1k 粉，能不能帮帮 zxh 呜 /kel

#### 思路

发现 $x,y$ 正负无关紧要，$(a,b),(x,y)$ 可以同时交换，所以先使 $x,y \ge 0$ 且 $a \le b$。

操作中三次 $a$ 相当于一次 $b$ 的移动（第一次与最后一次的方向抵消），所以令 $b=\min(b,3a)$。

所以斜向移动直到 $x$ 到达目标或 $y$ 到达目标（一直使用 $a$），然后 $a,b$ 轮换即可。

若 $x<y$，则到达后操作为 $b,a,b,a,\cdots$，否则为 $a,b,a,b,\cdots$。

答案为 $2a\min(x,y)+a\left|x-y\right|+(b-a)\dfrac{\left|x-y\right|}{2}$，当 $x<y$ 时只需要将分数线上方 $+1$ 即可（因为此时序列为 $b,a,b,a,\cdots$）。

写起来极度简洁。详见代码（没刻意压，12 Lines & 295 Bytes）。

#### 代码

:::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
main(){
    long long t,a,b,x,y;
    cin>>t;
    while(t--){
        cin>>a>>b>>x>>y;
        if(a>b)swap(a,b),swap(x,y);
        x=abs(x),y=abs(y),b=min(3*a,b);
        cout<<min(x,y)*2*a+abs(x-y)*a+(abs(x-y)+(x<y))/2*(b-a)<<endl;
    }
}
```
:::

---

### 题解 3：题解：AT_abc462_e [ABC462E] Alternating Costs

- 作者：Re_FYCCCCTA（UID 923403）
- 发布时间：2026-06-17 19:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0c3v1d2g

### [AT_abc462_e Alternating Costs](https://www.luogu.com.cn/problem/AT_abc462_e)

---

不妨令 $x=|x|,y=|y|$。

对于这种题目我们一般希望最优路径不绕弯路，那么我们考虑什么时候会绕弯路（也就是走最短路），如图：

![](https://cdn.luogu.com.cn/upload/image_hosting/7s8b4azn.png)

看左图，如果按照红线走，代价是 $a$；按照蓝线走，单价是 $3b$。因此当 $a>3b$ 时我们就会选择绕路。那么有没有可能绕的更远一点呢？答案是不可能，如右图，这样绕路走的代价一定含有若干倍的 $a$，不可能比 $a$ 小。因而我们可以令 $a=\min\{a,3b\},b=\min\{b,3a\}$，这样走出来的最优路径一定不会绕路。

接下来考虑贪心，手玩以下不难发现走折线能一直贪同一种代价，于是最优解一定是形如先一直走折线一直贪代价小的走，然后再直行到终点，如图：

![](https://cdn.luogu.com.cn/upload/image_hosting/5v84374x.png)

那么就好做了。注意细节的讨论（$x<y$ 和 $x>y$）。

---

### [代码](https://atcoder.jp/contests/abc462/submissions/76653355)

---

### 题解 4：题解：AT_abc462_e [ABC462E] Alternating Costs

- 作者：wrz_pussycat296（UID 1918972）
- 发布时间：2026-06-16 22:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/dbewm54q

## 思路

先挖掘一点点性质。此题因为上下是一样的，左右也是一样的，所以可以对 $x$ 和 $y$ 取绝对值。然后，我们发现同时交换 $a$ 和 $b$，$x$ 和 $y$ 也是没有影响的，我们于是同时交换让 $a\le b$。

然后我们考虑两种途径，一种是尽可能走的步数少，一种是尽可能多走 $a$，取最小值。

对于第一种，如果 $x>y$，那么在走完一串 $a$（右上右上右上）之后要一直往右走，那么就是先走 $y$ 个 $a$，然后反复走 $a$，$b$。如果 $x<y$，那么在走完一串 $a$（右上右上右上）之后要一直往上走，那么就是先走 $y$ 个 $a$，然后反复走 $b$，$a$。

这种很好理解，那么全走 $a$ 的那种呢？

![](https://cdn.luogu.com.cn/upload/image_hosting/vs3rqpaj.png)

红色的为走到 $(1,7)$，绿色的为走到 $(1,8)$。

可以发现，如果 $x+y$ 为偶数，那么正好一左右一上下，答案即为 $x$ 与 $y$ 的最大值乘 $2$。如果为奇数，那么如果 $x>y$ 就要多走一个，否则少走一个。

然后两种求最小值即可。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int T,a,b,x,y;
signed main(){
    cin>>T;
    while(T--){
        cin>>a>>b>>x>>y;
        x=abs(x),y=abs(y);
        if(a>b){
            swap(a,b),swap(x,y);
        }
        int jl;
        if(x>y)jl=min(x,y)*a*2+(max(x,y)-min(x,y))/2*b+(max(x,y)-min(x,y)+1)/2*a;
        else jl=min(x,y)*a*2+(max(x,y)-min(x,y))/2*a+(max(x,y)-min(x,y)+1)/2*b;
        int jl2;
        if((x+y)%2==0)jl2=max(x,y)*2*a;
        else{
            if(x<y)jl2=max(x,y)*2*a+a;
            else jl2=max(x,y)*2*a-a;
        }
        cout<<min(jl,jl2)<<'\n';
    }
}
```

[AC 记录](https://atcoder.jp/contests/abc462/submissions/76675275)

---

### 题解 5：题解：AT_abc462_e [ABC462E] Alternating Costs

- 作者：srp_Ethan（UID 1115455）
- 发布时间：2026-06-16 18:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lhqcj1qy

[$\mathcal{Link}$](https://atcoder.jp/contests/abc462/tasks/abc462_e)
## 思路
首先挖掘一些性质：
>如果相邻两个时间点行走的方向不同，那么它们花费的代价是相同的。
>
应该很好理解。

利用这个性质，我们发现，可以水平和竖直交替地走一段，最后剩的一定是一条直线（水平或竖直）。

如果 $A\le B$，那么就先水平方向走；如果 $A>B$，那么就先竖直方向走。总之交替走这一段一定能取到最小值。

关键是最后的一条直线。前面一定走了偶数步，因此下一步就是奇数步。如果是横着走，那么第一步就是 $A$，第二步就是 $B$，以此类推；如果是竖着走，那么第一步就是 $B$，第二步就是 $A$，以此类推。

这样真的对吗？
::::success[对]
设想这样一种情况：只需要向左走一步（即 $k=1$），$A=4$，$B=1$，怎样走最优呢？

一般我们直接想到的是：直接向左走一步不就完事了吗？花费为 $A=4$。

再思考一下：如果我绕路走，先向上，再向左，最后向下。花费为 $3B=3$，绕路走反而更优。
::::
::::error[错]
恭喜你，答对了。

你应该已经理解了可以用 $3B$ 换一个 $A$，用 $3A$ 换一个 $B$ 了。那么请思考一个问题：有没有可能先左下左下……，再用 $3B$ 换一个 $A$ 呢？

答案是否定的。因为 $A$ 既然能作为奇数次向左的代价，那么 $A$ 一定是小于 $B$ 的，要不然它是怎么成为交替走的代价的呢？
::::
## 代码
::::success[[AC](https://atcoder.jp/contests/abc462/submissions/76647220)]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define oo 1e18
#define pii pair<int, int>
#define fi first
#define se second
#define for1(i, a, b) for (int i = (a); i <= (b); i++)
#define for2(i, a, b) for (int i = (a); i >= (b); i--)
#define pr(x) cout << #x << " = " << (x) << "\n"
const int N = 1e6 + 5;
int TT = 1;

void solve()
{
	int a, b, x, y; cin >> a >> b >> y >> x;
	int u = abs(x), l = abs(y);
	int t = min(u, l);
	int ans = t * 2 * min(a, b);
	u -= t, l -= t;
	if (u) ans += (u + 1) / 2 * min(b, 3 * a) + u / 2 * min(a, 3 * b);
	else ans += (l + 1) / 2 * min(a, 3 * b) + l / 2 * min(b, 3 * a);
	cout << ans << "\n";
}

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    //freopen(".in", "r", stdin);
    //freopen(".out", "w", stdout);
    cin >> TT;
    while (TT--)
        solve();

    return 0;
}
```
::::

---

### 题解 6：题解：AT_abc462_e [ABC462E] Alternating Costs

- 作者：liluhexuan（UID 1110924）
- 发布时间：2026-06-16 18:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kodpgcz7

~~我不会告诉你我擦着结束前五分钟的边过了它，而且是最慢的。~~

首先，我们先缩减情况数。$x$，$y$ 有负数时，可以通过按照坐标轴镜像对称；对于 $A<B$ 的情况，可以沿 $y=-x$ 这条直线对称（当然两个权值也要交换），这样路径中所有横着走的变竖着，竖着的变横着。而权值也交换，相当于每一条这样的路径都可以对应一个 $A>B$ 的路径，所以我们只需要看 $x,y>0$ 且 $A>B$ 的情况。

![](https://cdn.luogu.com.cn/upload/image_hosting/6pu0ow68.png)

（注意图中仅表示这样变换是等价的）

容易发现此时有一些点可以沿着 $y=-x$ 这条直线上方的折线往东南走（也就是图中蓝线的前半部分），容易发现这些线上的点这样走代价一定最优。于是我们称这条折线叫做“下界高速公路”。

那如果不在下界高速公路上呢？此时有两条线路，一条就是先沿它走，到一个特定点就转向成西南或者东北方向前行，直到终点即可。然后你会发现这线路也太曲折了吧！所以我们可以截弯取直~~治理荆江~~把走三次折线改成走一次代价 $A$ 的路（当然在此之前的路都是 $B$ 代价）。画图后不难发现，每次都是“三换一”，所以只要走三次 $B$ 代价不如走一次 $A$ 代价划算，那就把所有绕的远路都改直了就最优。具体如图：

![](https://cdn.luogu.com.cn/upload/image_hosting/gw6fdo2c.png)

我们实际可以把两种代价都算出来取最小值。不难发现统计先弯后直的容易一些。这个转折点容易发现是 $(y,y)$（如果在下界高速公路另一侧的情况就是 $x,x$，接下来的统计只考虑点在高速右侧的），然后直线的长度是 $x-y$，其中一半向上取整是 $A$ 代价路，其他的是 $B$ 代价。而折线的话，由图可知直线走 $x-y$ 的长度实际上走折线要 $(x-y) \times 2+1$ 这么长。根据它们各自的代价，即可求出；另外在左侧的，据图也不难得出。

代码：

```cpp
#include<vector>
#include<iostream>
#include<algorithm>
using namespace std;
#define int long long
const int N=1e5+10,P=998244353;
void slove(){
	int A,B,x,y;
	cin>>A>>B>>x>>y;
	if(x<0) x=-x;
	if(y<0) y=-y;
	if(A<B) swap(A,B),swap(x,y);
	if(x==y||x==y-1) 
		cout<<(x+y)*B<<endl;
	else if(x>y){
		int p=y*2*B,s=(x-y)-(x-y)/2;
		int z=((x-y)*2+1)*B;
		if((x-y)%2==0) z=(x-y)*2*B;
		cout<<p+min(z,(x-y)/2*B+s*A)<<endl;
	}
	else{
		int p=(2*x+1)*B,s=(y-x-1)-(y-x-1)/2;
		int z=((y-x-1)*2+1)*B;
		if((y-x-1)%2==0) z=(y-x-1)*2*B;
		cout<<p+min(z,(y-x-1)/2*B+s*A)<<endl;
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;
	cin>>T;
	while(T--) slove();
	return 0;
}
```

然后时间复杂度的话，明显是 $\mathcal O(T)$。

第不知道多少次~~无耻地~~求过。

---

### 题解 7：题解：AT_abc462_e [ABC462E] Alternating Costs

- 作者：是青白呀（UID 359270）
- 发布时间：2026-06-17 14:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5tblrczv

ABC 复健。

分类讨论题。$x$ 和 $y$ 两维是本质相同的，正负轴对应步数是相同的。因此将 $X,Y$ 取绝对值，同时若 $A>B$，则交换 $A,B$ 以及 $X,Y$，使得 $A\le B$。

观察发现，走 $X$ 方向的花费为奇数步 $A$，偶数步 $B$；走 $Y$ 方向的花费为奇数步 $B$，偶数步 $A$，因此在开始时，按 $XYXYXY\cdots$ 的方式走一定是不劣的。于是可以按照这个模式走，直到 $X,Y$ 某一方的剩余步数为 $0$。

下面需要对 $X,Y$ 的大小关系进行讨论。

- 若 $X>Y$，要走完剩下的 $X$ 方向，则走两步的方式有 $XX$ 和 $XYXY$，后者的两次 $Y$ 方向相反，回到原位。则对应的花费分别为 $A+B$ 和 $4A$，比较两者大小选择较小的一个即可。

   若 $X-Y$ 为奇数，即最后还剩余一步，再走一步 $X$ 即可花费有一个额外的 $A$。
  
- 若 $X<Y$，要走完剩下的 $Y$ 方向，则走两步的方式有 $YY$ 和 $XYXY$。对应的花费分别仍然为 $A+B$ 和 $4A$，比较两者大小选择较小的一个即可。

   若 $Y-X$ 为奇数，即最后还剩余一步，再走一步 $Y$ 的方式为 $Y$ 或 $XYX$，花费分别为 $B$ 和 $3A$，选择较小的一个花费即可。

总复杂度 $O(T)$。

```cpp
#include<bits/stdc++.h>
#define rep(i,j,k) for(int i=j;i<=k;i++)
#define repp(i,j,k) for(int i=j;i>=k;i--)
#define ls(x) (x<<1)
#define rs(x) ((x<<1)|1)
#define mp make_pair
#define sec second
#define fir first
#define pii pair<int,int>
#define lowbit(i) i&-i
#define int long long
#define qingbai qwq
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
const int N=2e5+5,M=2e6+5,S=(1<<15)+5,inf=(ll)1e18+7,mo=1e9+7;
const double eps=1e-8;
void read(int &p){
	int x=0,w=1;
	char ch=0;
	while(!isdigit(ch)){
		if(ch=='-')w=-1;
		ch=getchar();
	}
	while(isdigit(ch)){
		x=(x<<1)+(x<<3)+ch-'0';
		ch=getchar();
	}
	p=x*w;
}
int T;
void solve(){
    int a,b,x,y,ans=0;
    read(a),read(b),read(x),read(y),x=abs(x),y=abs(y);
    if(a>b)swap(a,b),swap(x,y);
    int minv=min(x,y);
    ans=2*minv*a,x-=minv,y-=minv;
    if(x){
        if(b>=3*a){
            if(x%2==0)ans+=2*x*a;
            else ans+=(2*x-1)*a;
        }
        else{
            if(x%2==0)ans+=x/2*(a+b);
            else ans+=x/2*(a+b)+a;
        }
    }
    else if(y){
        if(b>=3*a){
            if(y%2==0)ans+=2*y*a;
            else ans+=(2*y+1)*a;
        }
        else{
            if(y%2==0)ans+=y/2*(a+b);
            else ans+=y/2*(a+b)+b;
        }
    }
    printf("%lld\n",ans);
}
signed main(){
    read(T);
    while(T--)
        solve();
    return 0;
}
```

---

### 题解 8：题解：AT_abc462_e [ABC462E] Alternating Costs

- 作者：chrispang（UID 786127）
- 发布时间：2026-06-16 22:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z5o1yyy1

# 题目大意

在一个平面直角坐标系上，有一个起点 $(0,0)$ 与一个终点 $(ex,ey)$，你可以进行多次操作（也可以不操作），第 $i$ 次操作具体如下：

- 若 $i$ 为奇数，则从 $(x,y)$ 移动到 $(x-1,y)$ 或 $(x+1,y)$ 的代价为 $A$，从 $(x,y)$ 移动到 $(x,y-1)$ 或 $(x,y+1)$ 的代价为 $B$。
- 若 $i$ 为偶数，则从 $(x,y)$ 移动到 $(x-1,y)$ 或 $(x+1,y)$ 的代价为 $B$，从 $(x,y)$ 移动到 $(x,y-1)$ 或 $(x,y+1)$ 的代价为 $A$。

问从起点移动到终点的最小代价。

# 题目分析

由于题目的操作种类只与当前操作的奇偶性相关，因此考虑每两个操作为一个周期。

若多次操作完毕后当前点从 $(x,y)$ 移动到了 $(x\pm 1,y\pm 1)$，即斜对角：

- 若是先横再竖，则代价为 $A+A$。
- 若是先竖再横，则代价为 $B+B$。
- 即总代价为 $way_1=\min(2A,2B)$。

若多次操作完毕后当前点从 $(x,y)$ 移动到了 $(x\pm 2,y)$ 或 $(x,y\pm 2)$，即直线：

- 若是直接按直线走，则代价为 $A+B$。
- 若是走两次斜对角，则代价为 $2way_1$。
- 即总代价为 $way_2=\min(A+B,2way_1)$。

---

设 $(0,0)$ 到 $(x,y)$ 的曼哈顿距离为 $P$，则 $P=|x|+|y|$。按 $P$ 的奇偶性进行分讨。

## $P$ 为偶数

若 $P$ 为偶数，那么走整数次周期就可以走完了：

> 设 $work(x,y)$ 表示从 $(0,0)$ 走到 $(x,y)$ 的最小代价，要求 $|x|+|y|$ 为偶数，此处假设 $|x|\ge|y|$。
> 
> 因此我们可以先按斜对角走 $|y|$ 次，然后再按直线走 $\frac{|x|-|y|}{2}$ 次，即代价为 $|y|\times way_1+\frac{|x|-|y|}{2}\times way_2$。

那么此时答案为 $work(x,y)$。

## $P$ 为奇数

若 $P$ 为奇数，那么要走整数次周期再加一次奇数操作：

> 我们考虑走到终点旁边，即 $(ex\pm 1,ey)$ 或 $(ex,ey\pm1)$，然后再多走一步，那么答案就四种情况，也很显然了。

不写了，有点长，见代码。

# 代码实现

```cpp line-numbers
#include <bits/stdc++.h>
#define ll long long
using namespace std;

ll a, b, ex, ey;
ll work(ll x, ll y, ll a, ll b) {
    x = abs(x), y = abs(y);
    if (x < y) swap(x, y);
    
    ll way1 = min(2 * a, 2 * b);
    ll way2 = min(a + b, 2 * way1);
    
    return y * way1 + ((x - y) / 2) * way2;
}

void solve() {
    cin >> a >> b >> ex >> ey;
    
    ll ans = 0;
    if ((abs(ex) + abs(ey)) % 2 == 0) {
        ans = work(ex, ey, a, b);
    } else {
        ll res1 = a + work(ex - 1, ey, a, b);
        ll res2 = a + work(ex + 1, ey, a, b);
        ll res3 = b + work(ex, ey - 1, a, b);
        ll res4 = b + work(ex, ey + 1, a, b);
        ans = min({ res1, res2, res3, res4 });
    }

    cout << ans << "\n";
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    
    int T; cin >> T;
    while (T--) solve();
    return 0;
}
```

---

### 题解 9：ABC462E 贪心+分类讨论+数学

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-06-16 06:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6suwbapq

::::info[故意打开炫耀的背景]{open}
首次场切 E 题，肯定要发篇题解纪念一下。

~~其实还是蒟蒻。~~
::::
::::info[大意]
在平面直角坐标系中，起点为原点，终点是任一点，坐标 $(X,Y)$。

现在，一共要走 $k$ 次，根据 $k$ 奇偶性讨论：
- 如果是奇数，左右移动成本为 $A$，上下移动成本为 $B$。
- 如果是偶数，左右移动成本为 $B$，上下移动成本为 $A$。
::::
::::info[想法一]
观察到可以把 $X$ 和 $Y$ 取绝对值，然后 $k$ 就是两个相加的和。然后求出奇数和偶数步分别有多少。令奇数 $j$ 个，偶数 $u$ 个，显然 $j=\lfloor \frac{k+1}{2} \rfloor$，$u=\lfloor \frac{k}{2} \rfloor$。

据此列方程，列出关于题目有关变量的多元一次方程。

:::warning[警告]
我真的列不出来！（可是据说正解就是这样列式子，一次函数求最值……看来还是太菜了）

:::
::::
::::info[想法二]
在想法一的基础上进行贪心，显然，对于一次移动，最好选择最对口的时机，比如，当 $A>B$ 时，如果要左右移动，最好选择偶数步。最后，发现还有剩余，消耗剩余。

代码应该很好写，简单贪心，重复部分封装函数。

:::info[Code]
```cpp
#include<iostream>
#include<cmath>
#define LL long long
#define F(i,k,n) for(int i=k;i<=n;++i)
#define RF(i,k,n) for(int i=k;i>=n;--i)
using namespace std;
void slv(LL&a,LL&b,LL c,LL &ans){
	LL k=min(a,b);
	ans+=k*c;
	a-=k;
	b-=k;
	return;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int _;
	cin>>_;
	while(_--){
		LL a,b,x,y;
		cin>>a>>b>>x>>y;
		x=abs(x);
		y=abs(y);
		LL k=x+y;
		LL j=(k+1)>>1;
		LL u=k>>1;
		LL ans=0;
		if(a==b){
			cout<<a*k<<'\n';
			continue;
		}
		if(a<b){//a is better
			slv(x,j,a,ans);
			slv(y,u,a,ans);
			slv(y,j,b,ans);
			slv(x,u,b,ans);
			
		}else{//b is better
			slv(y,j,b,ans);
			slv(x,u,b,ans);
			slv(x,j,a,ans);
			slv(y,u,a,ans);
			
		}
		cout<<ans<<'\n';
	}
	return 0;
}
```
:::
:::error[错误]
观察样例，会发现一些错误。

有的时候绕原路会不会更近呢？

赛时，我当然不会去提交……现在尝试提交：[评测记录](https://atcoder.jp/contests/abc462/submissions/76683148)。

显然，领回巨大 WA！（其实我挺好奇正式数据怎么能过一半的）
:::
::::
::::info[想法三]
在想法二基础上修改。

是的，有的时候，绕远路反而更近了，所以最后消耗的时候要判断，绕原路会不会更好？

凭借感觉，会发现，如果你要直走，去绕一小圈，是唯一可能更优的最优解（换句话说，也有可能是答案）。

如图，本来的红色路线，可以用蓝色路线代替。

![](https://cdn.luogu.com.cn/upload/image_hosting/tbfi611q.png)

观察题意，会发现，如果原来是直走，花费的是 $A$，那么绕原路刚好是 $3 \times B$，反之亦然。

由于是多走 $2$ 个单位，所以奇偶性也不用变化！

:::success[AC Code]
```cpp
#include<iostream>
#include<cmath>
#define LL long long
#define F(i,k,n) for(int i=k;i<=n;++i)
#define RF(i,k,n) for(int i=k;i>=n;--i)
using namespace std;
void slv(LL&a,LL&b,LL c,LL &ans){
	LL k=min(a,b);
	ans+=k*c;
	a-=k;
	b-=k;
	//cout<<ans<<endl;
	return;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int _;
	cin>>_;
	while(_--){
		LL a,b,x,y;
		cin>>a>>b>>x>>y;
		x=abs(x);
		y=abs(y);
		LL k=x+y;
		//cout<<"k="<<k<<endl;
		LL j=(k+1)>>1;
		LL u=k>>1;
		LL ans=0;
		if(a==b){
			cout<<a*k<<'\n';
			continue;
		}
		if(a<b){//a is better
			slv(x,j,a,ans);
			slv(y,u,a,ans);
			slv(y,j,min(3*a,b),ans);
			slv(x,u,min(3*a,b),ans);
			
		}else{//b is better
			slv(y,j,b,ans);
			slv(x,u,b,ans);
			slv(x,j,min(3*b,a),ans);
			slv(y,u,min(3*b,a),ans);
			
		}
		cout<<ans<<'\n';
	}
	return 0;
}
/*
5
1 2 -1 2
8 5 0 0
7 13 9 4
1 1 0 100
31 9 -74 -60

*/
```
[评测记录](https://atcoder.jp/contests/abc462/submissions/76662287)。
:::

::::
::::warning[不会有人又忘了吧]
十年 OI 一场空，不开 long long 见祖宗！！！
::::

---

### 题解 10：题解：AT_abc462_e [ABC462E] Alternating Costs

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-06-16 18:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ygqjq3u0

## 题意简述
给定 $a,b,x,y$。从 $(0,0)$ 开始，每次操作可以向上下左右移动一格。第奇数步时，在 $x$ 方向移动的花费为 $a$，在 $y$ 方向移动的花费为 $b$；偶数步反之。问到达 $(x,y)$ 的最小花费。

## 思路
由于对称性，不妨设 $x,y > 0$ 且 $a < b$。

先假设每一步只往正方向走，则奇数步有 $m_1 = \lceil \frac{x+y}{2} \rceil$，偶数步有 $m_2 = \lfloor \frac{x+y}{2} \rfloor$。根据贪心，应当尽量将 $x$ 方向放在奇数步，$y$ 方向放在偶数步。

考虑添加在 $x$ 或 $y$ 方向来回走的情况。

- 若 $x < m_1$。\
在 $x$ 方向添加一次来回后，$m_1,m_2$ 都加 $1$，$x$ 方向多了 $2$ 步放在奇数步中，$y$ 方向有 $1$ 步从奇数步变成偶数步，贡献为 $3a - b$。该操作最多进行 $m_1 - x$ 次。\
在 $y$ 方向添加一次来回后，$m_1,m_2$ 都加 $1$ ，$y$ 方向在奇数偶数步都多了 $1$ 步，一定更劣。
- 若 $y < m_2$\
在 $x$ 方向添加一次来回后，$m_1,m_2$ 都加 $1$ ，$x$ 方向在奇数偶数步都多了 $1$ 步，一定更劣。\
在 $y$ 方向添加一次来回后，$m_1,m_2$ 都加 $1$ ，$y$ 方向多了 $2$ 步放在奇数步中，$x$ 方向有 $1$ 步从奇数步变成偶数步，贡献为 $3a - b$。该操作最多进行 $m_2 - y$ 次。

综上所述，当 $3a - b < 0$ 时，我们可以添加 $\max\{m_1 - x, m_2 - y\}$ 次来回步，答案减少额外的 $(b-3a)\max\{m_1 - x, m_2 - y\}$。

单次询问时间复杂度 $O(1)$。
## 代码
~~十年 OI 一场空，不开 `long long` 见祖宗。~~
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
int t;
ll a, b, x, y, ans;
ll stp, m1, m2, ex;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> t;
  while (t--) {
    cin >> a >> b >> x >> y;
    x = abs(x);
    y = abs(y);
    if (a > b) {
      swap(a, b);
      swap(x, y);
    }
    stp = x + y;
    m1 = (stp + 1) >> 1;
    m2 = stp >> 1;
    ex = max(m1 - x, m2 - y);
    ans = a * stp + (b - a) * ex;
    if (3 * a - b < 0)
      ans += (3 * a - b) * ex;
    cout << ans << '\n';
  }
}
```

---

### 题解 11：ABC462E 题解

- 作者：Damon77（UID 981592）
- 发布时间：2026-06-14 09:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/keqy81xa

# 观前提示

本文采用折叠框写法，如果您想部分独立思考又没有头绪，十分建议您观看。

# 题意

你可以在一个平面直角坐标系里向上下左右走，当走第偶数步时，左右走花费 $a$，上下走花费 $b$；走第奇数步时，左右走花费 $b$，上下走花费 $a$。求从 $(0,0)$ 走到 $(x,y)$ 的花费。

# 思路

:::info[Hint 1]
我们注意到绕圈肯定不优，但是绕路可能更优，因此考虑分类讨论。
:::

:::info[Hint 2]
显然如果能交替方向走，那么当同时需要横向走和竖向走时，肯定能做到比直走更优，可以一直按照 $a$ 和 $b$ 中的较小值走。
:::

:::info[Hint 3]
这启示我们先斜着走折线，这一段的花费为 $2 \cdot \min(a,b)$ 然后剩下一部分单独考虑。
:::

:::info[Hint 4]
考虑剩下一部分，绕路也可能造成更优的结果，因为奇偶性问题，所以考虑把平行于 $x$ 轴或 $y$ 轴移动两个单位长度的花费。这里以平行于 $x$ 轴移动为例。

可以用四次移动（绕路）或者两次移动（不绕路）达到同样的效果，花费分别为 $2\cdot \min(a,b)$ 和 $a+b$。

![](https://cdn.luogu.com.cn/upload/image_hosting/aupxp163.png)

**注意图中绿色部分只是实际上走法截取的一部分，如果按照图中的走法，开头的绿色线应该是向上方向的。**

图中橙色为第一种方案，蓝色为第二种方案。

显然，这样进行移动一直到下次移动会跑过了（这时候走回头路显然不优）之前，这都是最优方案。
:::

:::info[Hint 5]
当需要平行移动的单位数为偶数时，做完上一个提示内的操作就到 $(x,y)$ 了，因此考虑为奇数的情况。还是之前的例子，此时仍然有两种走的方式，绕路 / 不绕路。

![](https://cdn.luogu.com.cn/upload/image_hosting/swfh2drh.png)

**注意图中绿色部分只是实际上走法截取的一部分，如果按照图中的走法，开头的绿色线应该是向上方向的。**

此时它们的花费由需要走的方向决定，因为这一步一定是第奇数步。这一部分也需要取最小值。

具体的花费见代码。
:::

# 代码

:::success[AC code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ls p<<1
#define rs p<<1|1
#define pb push_back

const ll N=2e5+10;
const ll M=2e3+10;
const ll inf=1e12;
const ll mod=1e9+7;

inline ll lowbit(ll x){
    return x&(-x);
}
ll t;
int mian(){
    ll a,b,x,y;
    cin>>a>>b>>x>>y;
    ll a2=a,b2=b;
    if(a>b) swap(a,b);
    ll aa=a+a;
    ll ans=0;
    ans+=min(abs(x),abs(y))*aa;//斜向走，注意正负问题
    ll qwq=abs(abs(x)-abs(y));//还需要平移多少
    if(qwq%2){
        ans+=min(a+b,2*aa)*(qwq/2);
        if(abs(x)>abs(y)){//奇数下，最后一次平移可以直接平移，也可以由三次移动得到，因此取最小值
            ans+=min(a2,3*b2);
        }
        else{
            ans+=min(b2,3*a2);
        }
    }   
    else{
        ans+=min(a+b,2*aa)*(qwq/2);//偶数下，直接走就能走到
    }
    cout<<ans<<'\n';
    return 0;
}
int main(){
    //ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    cin>>t;
    while(t--){
        mian();
    }
    return 0;
} 
```
:::

---

### 题解 12：题解：AT_abc462_e [ABC462E] Alternating Costs

- 作者：asd890123（UID 1074084）
- 发布时间：2026-06-16 17:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xo8pi2j2

由于左右移动的成本是一样的，上下移动的成本也是一样的，因此我们可以把 $x$ 和 $y$ 取绝对值（后文提到的 $x$ 和 $y$ 默认为取绝对值后的）。

一开始先水平、竖直移动交错着来或者反过来（根据 $a$ 和 $b$ 的大小关系确定），这一部分的移动成本是 $2 \times \min(a,b) \times \min(x,y)$。

然后接下来我们以 $a < b$ 且 $y<x$ 时举例，此时我们以移动两次为一个周期，一个方案是直接水平移动两次，成本为 $a + b$，另一个方案是先水平移动再竖直移动再水平移动（方向与第一次水平移动相反）再竖直移动，成本为 $4a$，两者取最小值即可，记得如果是剩余奇数次操作，最后还要加 $a$；其余三种情况同上，但是如果出现情况 $a>b$ 且 $y>x$ 或情况 $a<b$ 且 $y>x$ 则要先移动一次，成本为 $\min(\max(a,b),3\times \min(a,b))$。

代码：
```cpp
#include"bits/stdc++.h"
typedef long long ll;
int main(){
    std::cin.tie(0)->sync_with_stdio(0);
    int T;
    for (std::cin >> T;T--;){
        int a,b,x,y;std::cin >> a >> b >> x >> y;
        x = std::abs(x);
        y = std::abs(y);
        int minxy = std::min(x,y);
        ll ans = 0;
        if (a < b){
            ans = 2ll * a * minxy;
            x -= minxy;
            y -= minxy;
            if (y == 0){
                ans += (ll)(x / 2) * std::min<ll>(4ll * a,a + b);
                if (x % 2 == 1) ans += a;
            }
            else{
                if (y >= 1) ans += std::min<ll>(b,3ll * a);--y;
                ans += (ll)(y / 2) * std::min<ll>(4ll * a,a + b);
                if (y % 2 == 1) ans += a;
            }
        }
        else{
            ans = 2ll * b * minxy;
            x -= minxy;
            y -= minxy;
            if (y == 0){
                if (x >= 1) ans += std::min<ll>(a,3ll * b);--x;
                ans += (ll)(x / 2) * std::min<ll>(4ll * b,a + b);
                if (x % 2 == 1) ans += b;
            }
            else{
                ans += (ll)(y / 2) * std::min<ll>(4ll * b,a + b);
                if (y % 2 == 1) ans += b;
            }
        }
        std::cout << ans << '\n';
    }
    return 0;
}
```

---

