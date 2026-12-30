# AT_abc426_e [ABC426E] Closest Moment

- 难度：提高+/省选−（difficulty=4）
- 标签：二分, 三分, 平面几何
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc426_e

## 题目描述

Takahashi 和 Aoki 在一个二维平面上行走。

Takahashi 的起点为 $ (TS_X, TS_Y) $，终点为 $ (TG_X, TG_Y) $。Aoki 的起点为 $ (AS_X, AS_Y) $，终点为 $ (AG_X, AG_Y) $。

他们同时从各自的起点出发，以速度 $ 1 $ 沿直线朝各自的终点移动，并在到达终点时停下（注意，他们同时出发，但不一定同时到达终点停下）。

请你求出二者在他们之间的距离最短的时刻（包括刚出发时和到达终点后）时的距离。

此处距离为欧几里得距离。即，两点 $ (x_1,y_1),(x_2,y_2) $ 之间的距离定义为 $ \sqrt{(x_1-x_2)^2+(y_1-y_2)^2} $。

你需要解答 $ T $ 组测试用例。

## 输入格式

输入从标准输入给出，格式如下：

> $ T $   $ \text{case}_1 $   $ \text{case}_2 $   $ \vdots $   $ \text{case}_T $

其中 $ \text{case}_i $ 表示第 $ i $ 组测试用例。每组测试用例如下：

> $ TS_X $   $ TS_Y $   $ TG_X $   $ TG_Y $   $ AS_X $   $ AS_Y $   $ AG_X $   $ AG_Y $

## 输出格式

输出 $ T $ 行，第 $ i $ 行（$ 1\leq i\leq T $）为第 $ i $ 组测试用例的答案。

你的答案若与真值的绝对误差或相对误差不超过 $ 10^{-6} $，则被视为正确。

## 样例

### 样例输入 #1

```text
4
0 0 -2 2
-1 -1 4 4
4 0 2 0
6 0 8 0
1 0 1 1
-1 0 1 1
-8 9 2 6
-10 -10 17 20
```

### 样例输出 #1

```text
1.000000000000000
2.000000000000000
0.000000000000000
1.783905950993199
```

## 提示

### 样例说明 1

对于第一组测试用例，把时间 $ 0 $ 设为他们出发的时刻，二者的行为如下：

- 时间 $ 0 $：Takahashi 从 $ (0,0) $ 出发，沿直线朝 $ (-2,2) $ 以速度 $ 1 $ 前进。与此同时，Aoki 从 $ (-1,-1) $ 出发，向 $ (4,4) $ 以速度 $ 1 $ 前进。
- 时间 $ 2\sqrt{2} $：Takahashi 到达终点 $ (-2,2) $ 并停下。这时，Aoki 位于 $ (1,1) $，仍在移动。
- 时间 $ 5\sqrt{2} $：Aoki 到达终点 $ (4,4) $ 并停下。
 
二者的距离在时间 $ \frac{1}{\sqrt{2}} $ 时达到最小，此时 Takahashi 和 Aoki 分别位于 $ (-\frac{1}{2},\frac{1}{2}) $ 和 $ (-\frac{1}{2},-\frac{1}{2}) $，距离为 $ 1 $。

对于第二组测试用例，二者距离在刚出发时即已最小，此时的距离为 $ 2 $。

对于第三组测试用例，二者距离在二人都停下后最小，此时距离为 $ 0 $。

### 数据范围

- $ 1\leq T\leq 2\times 10^5 $
- $ -100\leq TS_X,TS_Y,TG_X,TG_Y,AS_X,AS_Y,AG_X,AG_Y \leq 100 $
- $ (TS_X,TS_Y)\neq (TG_X,TG_Y) $
- $ (AS_X,AS_Y)\neq (AG_X,AG_Y) $
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：ABC426E Closest Moment

- 作者：LSC666（UID 579692）
- 发布时间：2025-10-07 09:24
- 点赞：25
- 原文链接：https://www.luogu.com.cn/article/pqxgd5aq

发一篇纯数学题解。需要简单的高中数学知识。

解释一下我的变量命名：

高桥（Takahashi）从 $(sxa, sya)$ 走到 $(fxa, fya)$。

青木（Aoki）从 $(sxb, syb)$ 走到 $(fxb, fyb)$。

设一个始边方向为 $x$ 轴正方向，终边方向为高桥行进方向的角为 $\alpha$。

设一个始边方向为 $x$ 轴正方向，终边方向为青木行进方向的角为 $\beta$。

设高桥和青木走到终点的时间分别为 $ta$ 和 $tb$。不妨令 $ta \le tb$，即如果 $ta > tb$ 就交换。

分两个部分考虑：

第一部分，$0 \le t \le ta$。

高桥坐标：$(sxa + t \cos \alpha, sya + t \sin \alpha)$

青木坐标：$(sxb + t \cos \beta, syb + t \sin \beta)$

距离：

$$
\sqrt{(sxa - sxb + t(\cos \alpha - \cos \beta))^2 + (sya - syb + t(\sin \alpha - \sin \beta))^2}
$$

整理出来，根号里是一个关于 $t$ 开口向上的二次函数（**在特殊情况下是一个一次函数，需要特判**），就不打出来了。我们可以找到这个函数在 $[0, ta]$ 内的最小值。

第二部分，$ta < t \le tb$。此时高桥已经停下。

高桥坐标：$(fxa, fya)$

青木坐标：$(sxb + t \cos \beta, syb + t \sin \beta)$

距离：

$$
\sqrt{(sxb - fxa + t \cos \beta)^2 + (syb - fya + t \sin \beta)^2}
$$

整理出来，根号里是一个关于 $t$ 开口向上的二次函数（不会是一次函数）。我们可以找到这个函数在 $[ta, tb]$ 内的最小值。

将两部分求出的最小距离取 $\min$ 即可。

注意：由于运算过程比较复杂，涉及三角函数和根号，用纯数学方法做这道题有非常玄学的精度问题。下面是一些警示：

- 一定要开 `long double`，根号使用 `sqrtl()`。
- 避免使用三角函数，不要求角，用坐标直接求出 $\alpha$ 和 $\beta$ 的正余弦值。
- 由于先求最小距离的平方，再开根，当最小距离为 $0$ 时，求出来最小距离的平方可能是一个绝对值非常小的负数，此时开根会错误，应直接输出 $0$。
- 把全局变量改成局部变量（我也不知道为什么，但全局就是会错）。

如果用三分法求二次函数最小值，就可以不用注意这么多。但我不死心，调这个纯数学解调了好久。

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long double db;

db f(db a, db b, db c, db t) {
	return a * t * t + b * t + c;
}

db solve(db a, db b, db c, db l, db r) {
	// 查找凹函数 y = ax^2 + bx + c 在 [l, r] 内的最小值
	db sym = -b / (2 * a); // 对称轴
	if (sym >= l and sym <= r) return f(a, b, c, sym);
	else if (sym < l) return f(a, b, c, l);
	else return f(a, b, c, r);
}

int main() {
	int T;
	cin >> T;
	while (T--) {
		db sxa, sya, fxa, fya, sxb, syb, fxb, fyb;
		cin >> sxa >> sya >> fxa >> fya >> sxb >> syb >> fxb >> fyb;

		db ta = sqrtl((sxa - fxa) * (sxa - fxa) + (sya - fya) * (sya - fya));
		db tb = sqrtl((sxb - fxb) * (sxb - fxb) + (syb - fyb) * (syb - fyb));

		if (ta > tb) {
			swap(sxa, sxb);
			swap(sya, syb);
			swap(fxa, fxb);
			swap(fya, fyb);
			swap(ta, tb);
		}

		// 求三角函数值
		db sa = (fya - sya) / ta;
		db ca = (fxa - sxa) / ta;
		db sb = (fyb - syb) / tb;
		db cb = (fxb - sxb) / tb;

		db a = (ca - cb) * (ca - cb) + (sa - sb) * (sa - sb);
		db b = 2 * ((sxa - sxb) * (ca - cb) + (sya - syb) * (sa - sb));
		db c = (sxa - sxb) * (sxa - sxb) + (sya - syb) * (sya - syb);

		db ans;
		if (a == 0) ans = min(f(a, b, c, 0), f(a, b, c, ta)); // 一次函数
		else ans = solve(a, b, c, 0, ta);

		ans = min(ans, solve(
			1, 
			2 * ((sxb - fxa) * cb + (syb - fya) * sb), 
			(sxb - fxa) * (sxb - fxa) + (syb - fya) * (syb - fya),
			ta,
			tb
		));
		
		ans = max(ans, (db)0.0);
		printf("%.15Lf\n", sqrtl(ans));
	}
	return 0;
}
```

---

### 题解 2：AT_abc426_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-10-05 11:14
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/68hrr7hb

一眼三分。

没错啊，三分这个时间，然后根据时间算出两个人分别走到了哪个位置，最后根据这两个位置之间的欧几里得距离来三分判断就可以了。

好像也可以倍增，不过原理是一样的对吧。

这里先说一下如何根据时间算出这两个人分别走到了哪个位置。

为了简化，就说时间是 $step$，起点是 $(Sx,Sy)$，终点是 $(Ex,Ey)$。

其实很简单的，算出两个轴分别对应的增量，记 $\Delta x = Ex - Sx$ 以及 $\Delta y = Ey - Sy$；注意一定是 $E - S$ 不要搞反了哦！

显然还可以算出 $D$ 表示从 $(Sx,Sy)$ 到 $(Ex,Ey)$ 的欧几里得距离是多少。

看看 $step$ 在 $D$ 中的占比 $\frac{step}{D}$，然后用这个占比分别乘上 $\Delta x$ 和 $\Delta y$，那么这时候走到的 $Nx = Sx + \frac{step}{D} \times \Delta x$，同理 $Ny = Sy + \frac{step}{D} \times \Delta y$。

证明很简单，就是一个相似三角形，此处不多赘述。

那么三分的函数就完成了，直接做就行了……吗？错！

因为一个三分并不能解决问题。

发现两人虽然同时出发但不一定同时结束，也就是两个人分别的 $D$ 的值很可能是不一样的，这个时候就会引发非常奇怪的现象：在两人都行走的时候，和其中一人停住另外一人行走的时候，有可能出现两个底峰！也就是说，它不一定会是一个完整的二次函数或者一次函数！

那么就需要分成两段进行三分。

然后就结束了，代码……还算简单吧。

写的有点丑大家将就看吧。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define fr first
#define se second
#define pb push_back
using namespace std;
const LD eps = 1e-7;
int T;LD Sx[2],Sy[2],Ex[2],Ey[2],d[2],ans1,ans2;
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
LD Road(LD X1,LD Y1,LD X2,LD Y2){
    return sqrt((X1-X2)*(X1-X2)+(Y1-Y2)*(Y1-Y2));
}
LD Answer(LD step){
    LD X0=Ex[0],Y0=Ey[0],X1=Ex[1],Y1=Ey[1];
    if(step<d[0])
        X0=Sx[0]+step/d[0]*(Ex[0]-Sx[0]),
        Y0=Sy[0]+step/d[0]*(Ey[0]-Sy[0]);
    if(step<d[1])
        X1=Sx[1]+step/d[1]*(Ex[1]-Sx[1]),
        Y1=Sy[1]+step/d[1]*(Ey[1]-Sy[1]);
    return Road(X0,Y0,X1,Y1);
}
LD Find(LD l,LD r){
    for(int o=1;o<=100;o++){
        LD mid1=l+(r-l)/3.0;
        LD mid2=r-(r-l)/3.0;
        if(Answer(mid1)<Answer(mid2))r=mid2;
        else l=mid1;
    }return Answer(l);
}
int main(){
    cin>>T;
    while(T--){
        cin>>Sx[0]>>Sy[0]>>Ex[0]>>Ey[0];
        cin>>Sx[1]>>Sy[1]>>Ex[1]>>Ey[1];
        for(int i=0;i<=1;i++)
            d[i]=Road(Sx[i],Sy[i],Ex[i],Ey[i]);
        ans1=Find(0,min(d[0],d[1]));
        ans2=Find(min(d[0],d[1]),max(d[0],d[1]));
        printf("%.8Lf\n",min(ans1,ans2));
    }
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 3：题解：AT_abc426_e [ABC426E] Closest Moment

- 作者：Aurelia_Veil（UID 1717150）
- 发布时间：2025-10-07 16:27
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/zjr3g1i0

# 题解：AT\_abc426\_e \[ABC426E] Closest Moment

三分好题。

首先，我们要把运动分为两个部分：

1. 两人都在运动。
2. 只有一人运动。

其中，我们能知道他们的距离是成由远及近，随后由近及远的，于是便可以用三分，而这两个部分要分别三分求出答案再取最小值才为答案。

其次是如何准确的算距离，我们定义时间 $time$，表示当前运动时间，然后在定义 $time_a$ 和 $time_b$ 表示两人**真正**运动的时间，为两人运动时间总时间与当前时间的最小值，代码很容易想：

```cpp
//tima=timea,tima=timeb,tim=time
double tima=min(tim,at);
double timb=min(tim,bt);
```

提到了运动总时间我们就要算一算了，也就是直线距离公式 $\sqrt{(x_1-x_2)^2 + (y_1-y_2)^2}$，代码很容易想：

```cpp
//at,bt为两人运动总时间。
at=sqrt((abx-aex)*1.0*(abx-aex)+(aby-aey)*1.0*(aby-aey));
bt=sqrt((bbx-bex)*1.0*(bbx-bex)+(bby-bey)*1.0*(bby-bey));
```

然后思考在时间为 $time$ 的情况下，两人的位置，我们可以使用比例（速度一定，路程比等于时间比）来分别求出横坐标和纵坐标，公式如下：

```cpp
//aex,abx,aey,aby为起点和终点的坐标。
//bex,bbx,bey,bby同理为另一个人的起点和终点的坐标。
double xa=(aex-abx)*tima/at+abx;
double ya=(aey-aby)*tima/at+aby;
double xb=(bex-bbx)*timb/bt+bbx;
double yb=(bey-bby)*timb/bt+bby;
```

计算两人距离也是使用直线距离公式，代码同理：

```cpp
return (xa-xb)*(xa-xb)+(ya-yb)*(ya-yb);
```

将这些拼合在一起即为 `check` 函数：

```cpp
int abx,aby,aex,aey;
int bbx,bby,bex,bey;
double at;
double bt;
double check(double tim){
	double tima=min(tim,at);
	double timb=min(tim,bt);
	double xa=(aex-abx)*tima/at+abx;
	double ya=(aey-aby)*tima/at+aby;
	double xb=(bex-bbx)*timb/bt+bbx;
	double yb=(bey-bby)*timb/bt+bby;
	return (xa-xb)*(xa-xb)+(ya-yb)*(ya-yb);
}
```

最后拿出我的奇奇怪怪的模板（注意提高精度）：

```cpp
double minn=0x3f3f3f3f;
double l=0,r=min(at,bt);
while(l+3e-7<=r){
	double mid=(l+r)/2;
	double midl=check(mid);
	double midr=check(mid+1e-7);
	if(midl>midr){
		l=mid;
	}else if(midl<midr){
		r=mid;
	}else{
		l=mid;
		r=mid+1e-7;
		break;
	}
}
minn=check(l);
l=min(at,bt),r=max(at,bt);
while(l+3e-7<=r){
	double mid=(l+r)/2;
	double midl=check(mid);
	double midr=check(mid+1e-7);
	if(midl>midr){
		l=mid;
	}else if(midl<midr){
		r=mid;
	}else{
		l=mid;
		r=mid+1e-7;
		break;
	}
}
```

最后加上多测和其他小玩意，最终代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
int abx,aby,aex,aey;
int bbx,bby,bex,bey;
double at;
double bt;
double check(double tim){
	double tima=min(tim,at);
	double timb=min(tim,bt);
	double xa=(aex-abx)*tima/at+abx;
	double ya=(aey-aby)*tima/at+aby;
	double xb=(bex-bbx)*timb/bt+bbx;
	double yb=(bey-bby)*timb/bt+bby;
	return (xa-xb)*(xa-xb)+(ya-yb)*(ya-yb);
}
int main(){
	int T;
	scanf("%d",&T);
	while(T--){
		scanf("%d%d%d%d",&abx,&aby,&aex,&aey);
		scanf("%d%d%d%d",&bbx,&bby,&bex,&bey);
		at=sqrt((abx-aex)*1.0*(abx-aex)+(aby-aey)*1.0*(aby-aey));
		bt=sqrt((bbx-bex)*1.0*(bbx-bex)+(bby-bey)*1.0*(bby-bey));
		double minn=0x3f3f3f3f;
		double l=0,r=min(at,bt);
		while(l+3e-7<=r){
			double mid=(l+r)/2;
			double midl=check(mid);
			double midr=check(mid+1e-7);
			if(midl>midr){
				l=mid;
			}else if(midl<midr){
				r=mid;
			}else{
				l=mid;
				r=mid+1e-7;
				break;
			}
		}
		minn=check(l);
		l=min(at,bt),r=max(at,bt);
		while(l+3e-7<=r){
			double mid=(l+r)/2;
			double midl=check(mid);
			double midr=check(mid+1e-7);
			if(midl>midr){
				l=mid;
			}else if(midl<midr){
				r=mid;
			}else{
				l=mid;
				r=mid+1e-7;
				break;
			}
		}
		printf("%.15lf\n",sqrt(min(check(l),minn)));
	}
	return 0;
}
```

“几年”没写题解了，求点赞。

---

### 题解 4：solution of ABC426E

- 作者：b1tset（UID 697898）
- 发布时间：2025-10-04 22:29
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/dndb0gxz

### 前言
![](https://cdn.luogu.com.cn/upload/image_hosting/pmihc1k3.png)

### 思路

我们容易发现题目要求的东西似乎是个单峰函数。咔咔咔开写！诶诶怎么 WA 了，哼肯定是精度炸了，调调调……直到比赛结束也没调出来 QAQ。（本人真实经历）

仔细一想，会发现要分两种情况讨论。

- 俩人都在运动，此时两人距离是个凹函数。
- 一个人已经到终点了，另外一人还在运动，此时两人距离是一个**新的**凹函数。

也就是说，两个人的距离**并非只是一个凹函数**，而是**两个凹函数拼接而成**的。所以要做**两次三分**。

### 优美实现

::::success[先搞个 ```point``` 结构体存储点。]
```cpp
struct point {
	ld x, y;
} s1, t1, s2, t2;
```

::::
::::success[显然要写一个 ```dis``` 函数求两点距离。]
```cpp
ld dis(point &x, point &y) {
  return (ld)(sqrtl((x.x - y.x) * (x.x - y.x) + (x.y - y.y) * (x.y - y.y)));
}
```
::::
::::success[我们还得计算从一个起点向终点走 $k$ 个单位长度后所到达的点。]
```cpp
point get(point &x, point &y, ld le) {
  // x 是起点，y 是终点，le 是走的长度
	ld d = dis(x, y);
	if (fabs(le - d) <= EPS || le - d > EPS) return y; // 如果要走的长度大于等于走到终点的距离，返回终点
	ld lamda = le / d;
	ld dx = (y.x - x.x) * lamda;
	ld dy = (y.y - x.y) * lamda; // 相似型
	return (point){dx + x.x, dy + x.y};
}
```
::::
::::success[然后我们得实现求俩人在 $t$ 时刻的距离的函数。]
```cpp
ld f(ld t) {
	point A = get(s1, t1, t);
	point B = get(s2, t2, t);
	return dis(A, B);
}
```
::::
::::success[最后再把主函数实现下就做完了。]
```cpp
void sol() {
	cin >> s1.x >> s1.y;
	cin >> t1.x >> t1.y;
	cin >> s2.x >> s2.y;
	cin >> t2.x >> t2.y;
  // 第一段
	ld l = 0, r = fmin(dis(s1, t1), dis(s2, t2)), m1, m2;
	for (int i = 1; i <= 50; i++) {
		m1 = l + (r - l) / 3, m2 = r - (r - l) / 3;
		ld tI = f(m1), tII = f(m2);
		if (tI - tII > EPS) l = m1;
		else r = m2;
	}
	ld ans = f(l);
  // 第二段
	l = fmin(dis(s1, t1), dis(s2, t2)), r = fmax(dis(s1, t1), dis(s2, t2));
	for (int i = 1; i <= 50; i++) {
		m1 = l + (r - l) / 3, m2 = r - (r - l) / 3;
		ld tI = f(m1), tII = f(m2);
		if (tI - tII > EPS) l = m1;
		else r = m2;
	}
	ans = fmin(ans, f(l));
	cout << fixed << setprecision(15) << ans << '\n';
}
signed main() {
	ios :: sync_with_stdio(0); cin.tie(0); cout.tie(0);
	int t; cin >> t;
	while (t--) sol();
	return 0;
}
```
::::

[Submission](https://atcoder.jp/contests/abc426/submissions/69881858)

---

### 题解 5：题解：AT_abc426_e [ABC426E] Closest Moment

- 作者：CommandSR（UID 844860）
- 发布时间：2025-10-08 20:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vv8zykhc

## 题意

[link](https://www.luogu.com.cn/problem/AT_abc426_e)

## 题解

首先显然在两人都没到达终点时，两人距离 $f(t)$ 是关于 $t$ 的凸函数，可以三分求解最小值。

计算 $f(t)$ 只需要三角形相似即可。

但是最后还有一段一个人到了而另一个人还在走的时间段，此时 $f(t)$ 是关于 $t$ 的单调函数，可以直接算端点，当然三分也是对的。

## Code

```cpp
#include <bits/stdc++.h>
//#define int long long
#define ll long long
#define pc putchar
#define gc getchar
#define F(i, a, b) for (int i = (a); i <= (b); ++i)
#define D(i, a, b) for (int i = (a); i >= (b); --i)
#define TM cerr<<fabs(&Med-&Mbe)/1048576.0<<"MB "<<1.0*clock()/CLOCKS_PER_SEC*1000<<"ms\n";
#define FIO ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
using namespace std;
inline ll rd() {
	ll x = 0; bool f = 1; char ch = gc();
	while (ch < '0' || ch > '9') { if (ch == '-') f = 0; ch = gc(); }
	while (ch >= '0' && ch <= '9') x = (x << 1) + (x << 3) + (ch ^ 48), ch = gc();
	return (f ? x : (-x));
}
inline void wr(ll x) {
	if (x < 0) pc('-'), x = -x;
	if (x > 9) wr(x / 10);
	pc(x % 10 + '0');
}
#define x1 x_1
#define x2 x_2
#define y1 y_1
#define y2 y_2
double x1, x2, y1, y2, x3, x4, y3, y4;
double dis1, dis2;
double dis(double x1, double y1, double x2, double y2) {
	return sqrt(1.0*(x2-x1)*(x2-x1)+(y2-y1)*(y2-y1));
}
double f(double t) {
	double xx1, yy1, xx2, yy2;
	if (t >= dis1) {
		xx1 = x2;
		yy1 = y2;
	} else {
		double kk = t / dis1;
		xx1 = x1 + (x2 - x1) * kk;
		yy1 = y1 + (y2 - y1) * kk;
	}
	if (t >= dis2) {
		xx2 = x4;
		yy2 = y4;
	} else {
		double kk = t / dis2;
		xx2 = x3 + (x4 - x3) * kk;
		yy2 = y3 + (y4 - y3) * kk;
	}
	return dis(xx1, yy1, xx2, yy2);
}
double GOGO(double l, double r, int iter) {
	for (int i = 0; i < iter; i++) {
		double m1 = l + (r - l) / 3;
		double m2 = r - (r - l) / 3;
		if (f(m1) > f(m2)) l = m1;
		else r = m2;
	}
	return f((l + r) / 2);
}
int main() {
	int T;
	cin >> T;
	while (T--) {
		cin >> x1 >> y1 >> x2 >> y2;
		cin >> x3 >> y3 >> x4 >> y4;
		dis1 = dis(x1, y1, x2, y2);
		dis2 = dis(x3, y3, x4, y4);
		double tmin = min(dis1, dis2);
		double ans = GOGO(0, tmin, 200);
		double tmax = max(dis1, dis2);
		double ans2 = GOGO(tmin, tmax, 200);
		cout << fixed << setprecision(10) << min(ans, ans2) << '\n';
	}
	return 0;
}
```

---

### 题解 6：abc426e题解

- 作者：liuziqin（UID 631550）
- 发布时间：2025-10-05 16:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5gh2dha1

这题比较恶心，细节非常多。
## 思路
考虑将整个运动分为两个都在走和一个到达终点两部分。

设移动时间为 $t$，两条路径长度为 $d_1,d_2$ 用向量即可得到两个点的坐标分别为
$$
(\frac{t}{d_1}x_2+\frac{d_1-t}{d_1}x_1,\frac{t}{d_1}y_2+\frac{d_1-t}{d_1}y_1)
\\(\frac{t}{d_2}x_4+\frac{d_2-t}{d_2}x_3,\frac{t}{d_2}y_4+\frac{d_2-t}{d_1}y_3)
$$
由此我们可以注意到距离为关于 $t$ 的抛物线，考虑用[三分](https://www.luogu.com.cn/problem/P3382)求极值。

对于第二段我们也可以求出距离为
$$
\sqrt{(\frac{t}{d_1}x_2+\frac{d_1-t}{d_1}x_1-x_4)^2+(\frac{t}{d_1}y_2+\frac{d_1-t}{d_1}y_1-y_4)^2}
$$
同样是一个抛物线，用三分即可解决。

[code](https://atcoder.jp/contests/abc426/submissions/69877661)

---

### 题解 7：题解：AT_abc426_e [ABC426E] Closest Moment

- 作者：Trent900（UID 1145280）
- 发布时间：2025-10-07 13:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/w8f7573l

# ABC426E
我们令较短的走路时间为 $t_1$，较长时间为 $t_2$。先来考虑 $0$ 到 $t_1$ 时距离变化。我们不难发现，当距离下降到一个最小值之后，便只会上升不再下降。稍微推式子就会发现：两点距离和时间呈二次函数关系。可以用三分求解这段时间内的距离最小值。对于 $t_1$ 到 $t_2$ 的过程同理也可以用三分求解。答案取两个峰最大值即可。
- 有很多人 WA 就是因为只进行了一次三分，忽略了这个函数是分段函数，从而可能会有多个峰值。
::::success[代码]
我们可以使用结构体存储线段，点，并且将各种函数封装以便处理。
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;

struct pt{
    double x,y;
};

struct lin{
    double sx,sy,ex,ey;
    double len(){
        double dx=ex-sx,dy=ey-sy;
        return sqrt(dx*dx+dy*dy);
    }
    pt pos(double t){
        double dx=ex-sx,dy=ey-sy;
        double wh=len();
        t=min(t,wh);
        return {sx+(dx/wh*t),sy+(dy/wh*t)};
    }
} ta,ao;

double dis(pt a,pt b){
    double dx=a.x-b.x,dy=a.y-b.y;
    return sqrt(dx*dx+dy*dy);
}

double get(double tm){
    return dis(ta.pos(tm),ao.pos(tm));
}

void solve(){
    cin>>ta.sx>>ta.sy>>ta.ex>>ta.ey;
    cin>>ao.sx>>ao.sy>>ao.ex>>ao.ey;
    double tta=ta.len(),tao=ao.len();
    if(tta>tao){
        swap(tta,tao);
        swap(ta,ao);
    }//tta<tao

    double l=0,r=tta,midl,midr;
    while(l+1e-9<r){
        midl=(l+l+r)/3;
        midr=(l+r+r)/3;
        if(get(midl)>get(midr)) l=midl;
        else r=midr;
    }
    double ans=get(l);

    l=tta,r=tao;
    while(l+1e-9<r){
        midl=(l+l+r)/3;
        midr=(l+r+r)/3;
        if(get(midl)>get(midr)) l=midl;
        else r=midr;
    }
    ans=min(ans,get(l));
    cout<<fixed<<setprecision(15)<<ans<<"\n";
}

int main(){
    int t; cin>>t;
    while(t--){
        solve();
    }
    return 0;
}
```
::::

---

### 题解 8：AT_abc426_e [ABC426E] Closest Moment 题解

- 作者：KobeBeanBryantCox（UID 865625）
- 发布时间：2025-10-05 08:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2fnycnui

# AT_abc426_e [ABC426E] Closest Moment 题解

[题目传送门]()。

秒了，但是调半天。

## 题意

两个人在走线段，问相隔最近的时候距离是多少。

## 思路

根据初中知识，走直线，一次函数；两个人走直线的距离，二次函数。

发现是单峰的，此时可以愉快地三分了（当然也可以直接算对称轴）。

## AC 代码

实现的时候要注意看成分段函数（分两段），原因是一个人停止后另一个人可能不断靠近它，此时函数不一定单峰。

但是我比较奶龙，直接分了三段，不过不影响。

```cpp
#include<bits/stdc++.h>
#define Code using
#define by namespace
#define wjb std
Code by wjb;
int in()
{
	int k=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
	return k*f;
}
void out(int x)
{
	if(x<0)putchar('-'),x=-x;
	if(x<10)putchar(x+'0');
	else out(x/10),putchar(x%10+'0');
}
typedef long double ld;
const ld eps=1e-8;
ld tsx,tsy,tgx,tgy;
ld asx,asy,agx,agy;
ld f(ld x)
{
	ld d=sqrtl((tgx-tsx)*(tgx-tsx)+(tgy-tsy)*(tgy-tsy));
	ld xx1=tsx+min(x,d)/d*(tgx-tsx);
	ld yy1=tsy+min(x,d)/d*(tgy-tsy);
	d=sqrtl((agx-asx)*(agx-asx)+(agy-asy)*(agy-asy));
	ld xx2=asx+min(x,d)/d*(agx-asx);
	ld yy2=asy+min(x,d)/d*(agy-asy);
	return sqrtl((xx1-xx2)*(xx1-xx2)+(yy1-yy2)*(yy1-yy2));
}
ld three(ld l,ld r)
{
	while(r-l>eps)
	{
		ld mid1=(2*l+r)/3,mid2=(l+2*r)/3;
		if(f(mid1)<f(mid2))r=mid2;
		else l=mid1;
	}
	return f(l);
}
void work()
{
	tsx=in(),tsy=in(),tgx=in(),tgy=in(),asx=in(),asy=in(),agx=in(),agy=in();
	ld d1=sqrtl((tgx-tsx)*(tgx-tsx)+(tgy-tsy)*(tgy-tsy));
	ld d2=sqrtl((agx-asx)*(agx-asx)+(agy-asy)*(agy-asy));
	if(d1>d2)swap(d1,d2);
	printf("%.15Lf\n",min({three(0,d1),three(d1,d2),three(d2,400)}));
}
int main()
{
	for(int t=in();t--;work());
	return 0;
}
```

---

