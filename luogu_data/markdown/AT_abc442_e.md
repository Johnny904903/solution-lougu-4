# AT_abc442_e [ABC442E] Laser Takahashi

- 难度：提高+/省选−（difficulty=4）
- 标签：计算几何, 二分, 排序, 前缀和, 极角排序
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc442_e

## 题目描述

在一个二维平面上有 $N$ 个怪物。怪物的编号从 $1$ 到 $N$，怪物 $i$ 的坐标是 $(X_i,Y_i)$。这里，$(X_i,Y_i) \neq (0,0)$。(每个怪物都可以看作一个静止点。也就是说，怪物没有大小之分）。

高桥站在这个平面的原点。他的双眼总是发射出强大的激光，瞬间消灭他所面对方向上的怪物。如果在他面对的方向上存在多个怪物，则所有怪物都会被瞬间消灭。

青木正在进行 $Q$ 个 **独立** 的思想实验。第 $j$ 思想实验如下：

- 最初，高桥面向怪物 $A_j$ 的方向。从现在起，高桥将按顺时针方向旋转，并在朝向怪物 $B_j$ 的方向旋转时停止。在这里，一共会消灭多少只怪兽（包括怪兽 $A_j$ 和 $B_j$）？如果怪物 $A_j$ 和 $B_j$ 从原点出发的方向相同，那么高桥就不会旋转。

请找出每个思想实验的答案。

## 输入格式

输入内容由标准输入法提供，格式如下

>$N$ $Q$  
>$X_1$ $Y_1$  
>$X_2$ $Y_2$  
>$\vdots$  
>$X_N$ $Y_N$  
>$A_1$ $B_1$  
>$A_2$ $B_2$  
>$\vdots$  
>$A_Q$ $B_Q$

## 输出格式

输出 $Q$ 行。第 $j$ 行 $(1\leq j \leq Q)$ 应该包含第 $j$ 思想实验的答案。

## 样例

### 样例输入 #1

```text
5 4
0 1
1 -2
1 0
-2 0
3 0
4 1
1 4
5 4
3 5
```

### 样例输出 #1

```text
2
5
4
2
```

### 样例输入 #2

```text
2 1
1 2
1 2
1 2
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
8 10
-84 -60
-100 8
77 55
-14 -10
50 -4
-63 -45
26 -17
-7 -5
3 7
2 4
8 4
8 4
7 1
1 7
6 3
4 7
4 5
2 6
```

### 样例输出 #3

```text
3
8
4
4
5
8
6
8
7
8
```

## 提示

### 样例解释 1

![](https://img.atcoder.jp/abc442/ec8e15d827e64ccfdae57c4bad47cebc.png)

- 第 $1$ 个思想实验：最初，高桥面向怪物 $4$ 的方向（此时，怪物 $4$ 被摧毁）。从这里开始，他继续顺时针旋转，并在朝向怪物 $1$ 的方向时停止（此时，怪物 $1$ 被摧毁）。由于它没有朝向其他怪物，所以答案是 $2$。
- 第 $2$ 个思想实验：最初，高桥面向怪物 $1$ 的方向（此时，怪物 $1$ 被摧毁）。从这里开始，他继续顺时针旋转，沿途朝向怪物 $3$ 和 $5$ 的方向，因此它们被摧毁。当它继续向前旋转时，沿途朝向怪物 $2$ 的方向，因此怪物 $2$ 被摧毁。最后，当他面向怪物 $4$ 的方向时，他停止了旋转（此时，怪物 $4$ 被摧毁）。因此，答案为 $5$。
- 第 $3$ 个思想实验：怪物 $3, 5, 2, 4$ 被摧毁，所以答案是 $4$。
- 第 $4$ 个思想实验：怪物 $3, 5$ 被消灭，所以答案是 $2$。请注意，由于怪物 $3$ 和 $5$ 存在于原点的同一方向上，所以高桥根本没有旋转。

### 样例解释 2

同一坐标上可能存在多个怪物。

#### 限制因素

- $2\leq N \leq 2\times 10^5$
- $1\leq Q \leq 2\times 10^5$
- $-10^9\leq X_i,Y_i \leq 10^9$
- $(X_i,Y_i)\neq (0,0)$
- $1\leq A_j,B_j\leq N$
- $A_j\neq B_j$
- 所有输入值均为整数。

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：Fallef（UID 1903608）
- 发布时间：2026-01-25 20:48
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/klt37unb

# AT_abc442_e [ABC442E] Laser Takahashi 题解

## 题目大意
平面直角坐标系上有 $N$ 个怪物，坐标 $(X_i,Y_i)$。原点处的高桥会发射激光，消灭他面对方向上的所有怪物。

有 $Q$ 次询问：从面向怪物 $A$ 开始顺时针旋转到面向怪物 $B$，求总共被消灭的怪物数（包括 $A,B$）。

如果 $A,B$ 方向相同就不旋转。会同时消灭同一方向上的多个怪物。

## 思路

注意到 $X$ 和 $Y$ 的取值范围很大 $(-10^9\leq X_i,Y_i \leq 10^9)$，所以不能用 `atan2` 直接算角度，精度会炸，所以用象限 $+$ 叉积的方法来比较方向。

**核心**：
- **标准方向**：每个方向约分后唯一表示为 `(x/gcd, y/gcd)`，相同方向的怪物会同时被消灭。
- **排序**：所有方向按逆时针排序（用象限+叉积比较）。
- **前缀和**：预处理每个方向怪物数的前缀和，$O(1)$ 计算区间和。
      
**查询**：

设方向 $A$ 排序后位置为 $x$，方向 $B$ 排序后位置为 $y$：
- $x = y$：显而易见——该方向所有怪物，$\mathit{cnt}[x]$ 或 $\mathit{cnt}[y]$。
- $x > y$：顺时针从 $A$ 到 $B$ 在逆时针排序的方向上恰好覆盖区间 $[y, x]$，因此怪物数为 $\mathit{pre}[x] - \mathit{pre}[y-1]$。
- $x < y$：顺时针从 $A$ 到 $B$ 会经过整个圆周，跳过逆时针方向中 $A$ 和 $B$ 之间的那段 $[x+1, y-1]$，因此怪物数为 $(\text{总怪物数}) + \mathit{pre}[x] - \mathit{pre}[y-1]$。

**时间复杂度**：$O(N\log N + Q)$。

> 环形查询部分有点绕，画图秒懂： 
```
      2(90°)
     /      \
  3(180°)  1(0°)
     \      /
      4(270°)
```

## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N(2e5+5);
int n,q;
int cnt[N],id[N],pre[N]; //cnt:每方向怪物数 id:怪物方向编号 pre:前缀和
map<pair<int,int>,vector<int>>mp; //方向->怪物列表
vector<pair<int,int>>dir; //全部方向向量
bool cmp(pair<int,int>a,pair<int,int>b){
    auto[x1,y1](a);
    auto[x2,y2](b);
    bool p(y1>0 or !y1 and x1>0); //a在上半平面或正x轴
    bool q(y2>0 or !y2 and x2>0); //b在上半平面或正x轴
    if(p!=q) return p>q; //上半平面排前
    else return x1*y2>x2*y1; //同半平面逆时针排序(叉积)
}
signed main(){
    cin>>n>>q;
    for(int i=1,x,y;i<=n;++i){
        cin>>x>>y;
        int g(__gcd(abs(x),abs(y))); //约分统一方向
        if(g) x/=g,y/=g;
        if(!mp[{x,y}].size()) dir.push_back({x,y}); //新方向进列表
        mp[{x,y}].push_back(i); //怪物加入方向组
    }
    sort(dir.begin(),dir.end(),cmp); //逆时针排方向
    for(int i=0;i<dir.size();++i){
        cnt[i+1]=mp[dir[i]].size(); //记方向怪物数
        for(int k:mp[dir[i]]) id[k]=i+1; //记怪物方向编号
    }
    for(int i=1;i<=dir.size();++i) pre[i]=pre[i-1]+cnt[i]; //前缀和
    for(int a,b;q--;){
        cin>>a>>b;
        int x(id[a]),y(id[b]); //怪物方向编号
        if(x==y) cout<<cnt[x]<<'\n'; //同方向即该方向所有怪物
        else if(x>y) cout<<pre[x]-pre[y-1]<<'\n'; //逆时针区间和
        else cout<<pre[dir.size()]+pre[x]-pre[y-1]<<'\n'; //顺时针绕一圈
    }
}

---

### 题解 2：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：Risen_Wind（UID 427045）
- 发布时间：2026-01-25 19:56
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/j6c6u3xa

水题，比较难写。

首先对于旋转这种题，我们很容易想到要求角度，进而能想到可以算角度的三角函数值。

在任意角范围内，三角函数值的定义如下：

$\sin\alpha=\frac{y}{\sqrt{x^2+y^2}},\cos\alpha=\frac{x}{\sqrt{x^2+y^2}},\tan\alpha=\frac{y}{x}$

因为正切函数的定义域并不是全体实数，不方便使用，所以最好不要用正切值。另外两个任选。

于是我们就把题转化成了：在三角函数图像上有两个点，请问从起点走到终点或终点的一个周期后的点中经过了多少个点。

因为三角函数图像在某些定义域内具有单调性，我们可以使用二分来解决。

因为实现过分复杂，这里不细讲，相信各位读者看到这里应该也能写了。至于精度问题，使用 `long double` 就没事了。

[提交记录](https://atcoder.jp/contests/abc442/submissions/72737822)。

---

### 题解 3：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：Shellchen（UID 935896）
- 发布时间：2026-01-25 18:49
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/p8uy6vk7

这是一道非常神秘的题目，也是炸出了非常神秘的做法，比如按角度排序等。但是我太蒻了所以放个按斜率排序的。

注意到：

- 一条直线从与 $y$ 轴重合开始，不断绕原点旋转，旋转 $180\degree$ 后与 $y$ 轴重合，这期间斜率不断递减。
- 关于原点对称的两条线段斜率相等。

于是启发我们把所有点与原点连成的线段按 $x$ 坐标正负第一关键字（负的在前面），斜率第二关键字（递减）排序。

之后每次给定两个点，二分出与它们在同一直线上的下标上界与下界，然后判断左端点是否大于右端点计算区间大小即可。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+10,mod=1e9+7;
struct point
{
	int x,y,d;
}a[N],b[N];
bool operator<(const point& x,const point& y)
{
	if(x.d!=y.d) return x.d<y.d;
	else return x.y*y.x>y.y*x.x;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int n,q;
	cin>>n>>q;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i].x>>a[i].y;
		if(a[i].x>0)
		{
			if(a[i].y>0) a[i].d=3;
			else a[i].d=4;
		}
		else
		{
			if(a[i].y>0) a[i].d=2;
			else a[i].d=1;
		}
		b[i]=a[i];
	}
	sort(b+1,b+n+1);
	while(q--)
	{
		int x,y;
		cin>>x>>y;
		int p1=lower_bound(b+1,b+n+1,a[x])-b,p2=upper_bound(b+1,b+n+1,a[y])-b-1;
		if(p1<=p2) cout<<p2-p1+1<<'\n';
		else cout<<n-(p1-p2-1)<<'\n'; 
	}
    return 0;
}
```
:::

---

### 题解 4：题解：AT_abc442_e

- 作者：gavinliu266（UID 694360）
- 发布时间：2026-01-25 13:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ehae1rrs

# 思路
这个很显然要我们按极角排序，由于是顺时针转，所以应该降序。

有一个函数叫 `atan2(y,x)` 刚好可以帮我们实现对应的功能，但由于结果是浮点数，会有误差。

我们可以考虑将该函数与叉乘结合。如叉乘无法正确判断 $\overrightarrow{OA}=(0,-1)$ 与 $\overrightarrow{OB}=(1,1)$，会将 $\overrightarrow{OB}$ 排在 $\overrightarrow{OA}$ 之前，但很显然，$\overrightarrow{OA}$ 极角 $\frac{3}{2}\pi$，$\overrightarrow{OB}$ 极角 $\frac{1}{4}\pi$，排序后 $\overrightarrow{OA}$ 排在 $\overrightarrow{OB}$ 之前。

事实上如果极角相差小于 $\frac{\pi}{2}$，叉乘可以得到正确结果，证明显然。这样就可以使用叉乘来避免误差，这样就实现了排序。


排序完成后，我们对同一极角的进行记录，具体实现可以用并查集，查询很显然，可见代码注释。

# 代码实现
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 2e5 + 5;
int n, q;
struct node { 
    int id;
    ll x, y;
    double tg;
    bool operator<(const node &o) const { 
        if(fabs(tg - o.tg) > 1.5) return tg > o.tg;
        return x * o.y - y * o.x < 0;
    }
    bool operator==(const node &o) const {
        if(fabs(tg - o.tg) > 1.5) return 0;
        return x * o.y - y * o.x == 0;
    }
} p[N];
int fa1[N], fa2[N], rk[N];
int find(int *fa, int x) {
    if(fa[x] == x) return x;
    return fa[x] = find(fa, fa[x]);
}
int main() {
    scanf("%d%d", &n, &q);
    for(int i = 1; i <= n; ++i) {
        ll x, y;
        scanf("%lld%lld", &x, &y);
        p[i].id = i, p[i].x = x, p[i].y = y;
        p[i].tg = atan2(y, x);
        fa1[i] = fa2[i] = i;
    }
    sort(p + 1, p + n + 1);
    for(int i = 2; i <= n; ++i) {
        if(p[i] == p[i - 1])
            fa1[i] = find(fa1, i - 1);
    }  // 由于起点方向上所有的点都要包含，我们将这个值往前推
    for(int i = n - 1; i >= 1; --i)
        if(p[i] == p[i + 1])
            fa2[i] = find(fa2, i + 1);
    // 由于终点方向上所有的点都要包含，我们将这个值往后推
    for(int i = 1; i <= n; ++i)
        rk[p[i].id] = i;
    while(q--) {
        int a, b;
        scanf("%d%d", &a, &b);
        int st = find(fa1, rk[a]);
        int ed = find(fa2, rk[b]);
        if(st <= ed) {
            printf("%d\n", ed - st + 1);
            continue;
        }  // 判断是取中间还是两边（因为这原本是一个环）
        printf("%d\n", ed + n - st + 1);
    }
}
```

---

### 题解 5：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-01-25 10:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1ocu1dv0

大屎题。

可以把 $y$ 轴正半轴、第一象限、$x$ 轴正半轴、第二象限、$y$ 轴负半轴、第三象限、$x$ 轴负半轴以及第四象限的点分别标为 $1$ 至 $8$。这样在排序时可以直接按标号从小到大排序，会方便一些。对于在一二三四象限内的点，可以按斜率大小排序。注意不要用 double 存斜率以避免精度问题，可在两点比较时将除法转为乘法进行比较。

然后对于每次查询，二分找到第一个与 $A_i$ 相同象限且斜率相同的点 $p_1$，同时找到最后一个与 $B_i$ 相同象限且斜率相同的点 $p_2$。如果 $p_1 \le p_2$，答案为 $p_2-p_1+1$；否则，答案为 $N-p_1+1+p_2$。

:::warning[警示后人]{open}
~~我赛时思路完全正确，吃了 $10$ 发罚时后赛后才过，第一次看见的 perf 2400 就这么没了。~~

在排序时，如果两点都在同一坐标轴同一半轴上时，对结果不影响。但不能在排序函数中随便返回 $0$ 或 $1$，因为要保证严格弱序。随便按一个东西排序即可。详见高亮部分。
:::

```cpp line-numbers lines=32-32
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned ll
#define pii pair<int,int>
#define pli pair<ll,int>
#define pil pair<int,ll>
#define pll pair<ll,ll>
#define fi first
#define se second
#define gtc getchar
#define ptc putchar
using namespace std;
const int N=2e5+5;
int n,q;
int x[N],y[N];
int a,b;
int dy[N];//id的位置
int cnt[N];
struct node{
	//1:y+,2:一,3:x+,4:二,5:y-,6:三,7:x-,8:四
	int xiangxian;
	int x,y;
	int id;
	int new_id;
}p[N];
bool check(node p,node q){
	return 1ll*p.y*q.x==1ll*q.y*p.x;
}
bool cmp(node p,node q){
	if(p.xiangxian==q.xiangxian){
		if(p.xiangxian%2){
			return p.x<q.x;//这里不能写0或1
		}
		else{
			return 1ll*p.y*q.x>1ll*q.y*p.x;
		}
	}
	return p.xiangxian<q.xiangxian;
}
int main(){
	scanf("%d%d",&n,&q);
	for(int i=1;i<=n;i++){
		scanf("%d%d",x+i,y+i);
		p[i].x=x[i];
		p[i].y=y[i];
		p[i].id=i;
		if(x[i]>0&&y[i]>0) p[i].xiangxian=2;
		else if(x[i]>0&&y[i]<0) p[i].xiangxian=4;
		else if(x[i]<0&&y[i]<0) p[i].xiangxian=6;
		else if(x[i]<0&&y[i]>0) p[i].xiangxian=8;
		else if(x[i]>0&&y[i]==0) p[i].xiangxian=3;
		else if(x[i]<0&&y[i]==0) p[i].xiangxian=7;
		else if(y[i]>0&&x[i]==0) p[i].xiangxian=1;
		else if(y[i]<0&&x[i]==0) p[i].xiangxian=5;
	}
	sort(p+1,p+n+1,cmp);
//	return 0;
	for(int i=1;i<=n;i++){
		cnt[p[i].id]=i;
		p[i].new_id=i;
		dy[p[i].id]=i;
	}
	while(q--){
		scanf("%d%d",&a,&b);
		int st=dy[a],en=dy[b];
//		cout<<"sten1:"<<st<<' '<<en<<endl;
		int l=1,r=st,mid;
		while(l<=r){
			mid=l+r>>1;
			if(p[mid].xiangxian==p[st].xiangxian&&(p[st].xiangxian%2||check(p[mid],p[st]))){
				r=mid-1;
			}
			else{
				l=mid+1;
			}
		}
		st=max(l,1);
		l=en;
		r=n;
		while(l<=r){
			mid=l+r>>1;
			if(p[mid].xiangxian==p[en].xiangxian&&(p[en].xiangxian%2||check(p[mid],p[en]))){
				l=mid+1;
			}
			else{
				r=mid-1;
			}
		}
		en=min(r,n);
//		cout<<"sten2:"<<st<<' '<<en<<endl;
		if(st<=en){
			printf("%d\n",en-st+1);
		}
		else{
			printf("%d\n",n-st+1+en);
		}
	}
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc442/submissions/72739933)。

---

### 题解 6：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：xiaoke2021（UID 592751）
- 发布时间：2026-01-25 19:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/50qhhub5

定义 $1$：**激光** 指原点和平面直角坐标系上一点所连 **射线**，端点为原点。

定义 $2$：激光 $l$ 的 **斜率** 指满足下列任一条件的二元组 $(y,x)$：

- $(y,x)=(1,0)$ 或 $(y,x)=(-1,0)$；
- $x,y \in \mathbb{N}^+$ 且 $\gcd(x,y) = 1$。

定义 $3$：一个斜率 $(y,x)$ 的 **值** 是：

- 当 $(y,x)=(1,0)$ 时，这个值是正无穷；
- 当 $(y,x)=(-1,0)$ 时，这个值是负无穷；
- 否则，这个值是 $\frac{y}{x}$。

注意这里对斜率的定义。这不是常规的定义。

---

考虑分类讨论。

1. 当激光在第一、四象限时，我们发现，当激光（即正比例函数在一、四象限的图像）顺时针旋转时，其斜率值逐渐降低；特别地，当激光与 $y$ 轴正半轴重合时，我们认为其斜率为 **正无穷**。
2. 当激光在第三、二象限时，我们发现，当激光（即正比例函数在三、二象限的图像）顺时针旋转时，其斜率值逐渐降低；特别地，当激光与 $y$ 轴负半轴重合时，我们认为其斜率为 **负无穷**。

于是我们得出结论：在第一、四象限内顺时针旋转时，激光的斜率单调不升；在第三、二象限内顺时针旋转时，激光的斜率单调不升；激光顺时针跨过 $y$ 轴时，斜率突然上升。

所以可以得出做法：

1. 将第一、四象限的激光以及在 $y$ 轴正半轴的激光放到一起，按斜率从大到小排序，将排序好的斜率放到序列 $a$ 中；
2. 将第三、二象限的激光以及在 $y$ 轴负半轴的激光放到一起，按斜率从大到小排序，将排序好的斜率放到序列 $b $ 中；
3. 依次统计序列 $a$ 和序列 $b$ 中 **每种斜率的数量**，将这些数量依次放入序列 $t$ 中。此时序列 $t$ 中的值组成了一个环，所以接着断环为链，将序列 $t$ 自我复制一遍，求前缀和。对于每次询问，在前缀和上求出激光扫过的怪物数量。

[AC code.](https://atcoder.jp/contests/abc442/submissions/72737013)

---

### 题解 7：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：MonKeySort_ZYczc（UID 1524111）
- 发布时间：2026-01-25 11:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lvjcjsf7

第一次写极角排序。  
## 思路流程  
发现高桥位置一直都在原点，这是个很好的性质啊，我们如果能算出每个点转换为极坐标后的极角，把每个点按极角进行排序，那么从一个点顺时针到另一个点，它们能覆盖到的点在排序后的数组上是连续的一段（数组看成环形）。  
一般对于极角我们可以直接调用 ```atan2(y,x)``` 来计算其值（为什么不是 ```atan(y/x)```？因为四个象限都可能存在点，```atan(y/x)``` 不能分出象限）或者看成向量，利用每个点坐标交叉相乘比较极角大小。  
由于第一次写，代码中采用 ```atan2(y,x)``` 计算，但被卡了 3 发精度，最后 ```long double``` 然后 ```eps``` 开到 $10^{-25}$ 才过（不过说 $10^{-19}$ 就够）。  
然后算数量直接二分就行。  
时间复杂度 $O((n+q)\log n)$。 
 ## 代码实现  
 代码中极角有乘 ```-1.0``` 是因为一开始二分写错了。  
 [Link](https://atcoder.jp/contests/abc442/submissions/72712034)。

---

### 题解 8：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：__Lavender__（UID 1208773）
- 发布时间：2026-01-24 22:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/evtapg47

赛时在二维数点里卡了 $20$ 分钟。。。

我们先假设高桥先生沿 $y$ 轴正方向开始射，并顺时针转一圈回到 $y$ 轴，注意到这样每个点被扫到的顺序是固定的，于是我们可以考虑进行排序，询问时根据扫序序列的下标映射进行两点之间的区间求和即可。

下面考虑如何排序，可以先按顺序分成 $4$ 个部分（注意不是象限），即右上为 $1$，右下为 $2$，左下为 $3$，左上为 $4$。若两点所属部分不同，直接可以确定顺序。否则，我们可以按照其与坐标轴夹角 $\theta$ 的大小进行排序，其中 $1,3$ 部分可以与 $y$ 轴夹角，$2,4$ 部分与 $x$ 轴夹角。但是角度不好求，可以使用 $\tan \theta$ 的值来辅助比较，具体的可以自己画图进行理解。

~哦原来这东西叫极角排序呀~
### Code
```
#include<iostream>
#include<algorithm>
#include<vector>
#define int long long
using namespace std;
const int N=2e5+5;
int n,q;
struct point{
	int x;
	int y;
	int idx;
}a[N];
vector<int>v;
int to[N];
int range(point p){//分区域
	int x=p.x,y=p.y;
	if(x>=0&&y>0)	return 1;
	else if(x>0&&y<=0)	return 2;
	else if(x<=0&&y<0)	return 3;
	else if(x<=0&&y>=0)	return 4;
}
bool cmp(point a,point b){
	int ra=range(a),rb=range(b);
	if(ra!=rb)	return ra<rb;
	if(ra==1)	return a.x*b.y<b.x*a.y;//为保证精度一定要移项
	else if(ra==2)	return (-a.y)*b.x<(-b.y)*a.x;
	else if(ra==3)	return a.x*b.y<b.x*a.y;
	else	return a.y*(-b.x)<b.y*(-a.x);
}
bool equal(point a,point b){//是否同时射到
	int ra=range(a),rb=range(b);
	if(ra!=rb)	return false;
	if(ra==1)	return a.x*b.y==b.x*a.y;
	else if(ra==2)	return (-a.y)*b.x==(-b.y)*a.x;
	else if(ra==3)	return a.x*b.y==b.x*a.y;
	else	return a.y*(-b.x)==b.y*(-a.x);
}
int getsum(int l,int r){
	if(l<=r)	return v[r]-v[l-1];
	else	return v[v.size()-1]-v[l-1]+v[r];
    //扫的范围经过y轴正方向特殊处理
}
signed main(){
	cin>>n>>q;
	for(int i=1;i<=n;i++){
		cin>>a[i].x>>a[i].y;
		a[i].idx=i;
	}
	sort(a+1,a+n+1,cmp);//极角排序
	v.push_back(0);
	v.push_back(1);
	to[a[1].idx]=1; 
	for(int i=2;i<=n;i++){
		if(equal(a[i],a[i-1])){
			to[a[i].idx]=v.size()-1;
			v[v.size()-1]++;
			continue;
		}
		v.push_back(1);
		to[a[i].idx]=v.size()-1;
	}//同时射到的点的处理
	for(int i=1;i<v.size();i++)	v[i]+=v[i-1];//前缀和
	for(int i=1;i<=q;i++){
		int l,r;
		cin>>l>>r;
		cout<<getsum(to[l],to[r])<<"\n";
	}
	return 0;
}
```

---

### 题解 9：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：DimStar（UID 755179）
- 发布时间：2026-01-25 18:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rca8gxp1

## Solution

偷懒方法。

前置知识：三角函数。

介绍一个函数：`atan(y,x)`。

[atan2，atan2f，atan2l - cppreference.cn - C++参考手册](https://cppreference.cn/w/c/numeric/math/atan2)。

这个函数的作用就是返回 $\dfrac{y}{x}$ 的反正切。

直白一点：

![](https://cdn.luogu.com.cn/upload/image_hosting/oa0xgkf0.png)

返回的是一个值域为 $[-\pi,\pi]$ 的值，即弧度制下的该角大小。

然后对于每个怪物求它到原点连线的角度，为了方便，我们还把所有角复制一遍加上 $2\pi$ 以处理跨过 $x$ 轴正半轴的情况，然后将这 $2N$ 个角排序。

注意激光的旋转方向是顺时针，而 `atan2()` 求的是逆时针方向的角度，所以事实上在我们眼里激光是从 $B_j$ 转到 $A_j$。

还有，若怪物 $A_j$ 到原点连线的角度小于怪物 $B_j$ 到原点连线的角度，则旋转范围的右界是怪物 $A_j$ 到原点连线的角度加 $2\pi$。

最后二分找有多少个怪物到原点连线的角度在这个范围内即可。

但是你如果直接这样做可能会过不了最后两个点，其实是精度问题。

所以全部使用 `long double` 即可，`atan2()` 也要换成 `atan2l()`。

## Code

```cpp
#include <bits/stdc++.h>
#define nmf(i, s, e) for (int i = (s); i <= (e); i++)
#define ref(i, s, e) for (int i = (s); i >= (e); i--)
using namespace std;
typedef long long LL;
typedef unsigned long long uLL;
#define PI 3.141592653589793238462643383279L
using namespace std;
struct Monster
{
	int x, y;
	long double angle;
	void calc()
	{
		angle = atan2l(y, x);
	}
} monsters[200005];
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int n, q;
	cin >> n >> q;
	nmf(i, 1, n)
	{
		cin >> monsters[i].x >> monsters[i].y;
		monsters[i].calc();
	}
	vector<long double> angles;
	nmf(i, 1, n) angles.emplace_back(monsters[i].angle), angles.emplace_back(monsters[i].angle + 2 * PI);
	sort(angles.begin(), angles.end());
	int a, b;
	while (q--)
	{
		cin >> a >> b;
		long double left = monsters[b].angle;
		long double right = monsters[a].angle;
		if (right < left)
			right += 2 * PI;
		int lpos = lower_bound(angles.begin(), angles.end(), left) - angles.begin();
		int rpos = upper_bound(angles.begin(), angles.end(), right) - angles.begin();
		cout << rpos - lpos << '\n';
	}
	return 0;
}

```

---

### 题解 10：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：wurang（UID 836786）
- 发布时间：2026-01-25 19:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/loryp7nj

显然需要 $O(q \log n)$ 的做法，由于覆盖的是一个区间，考虑排序后二分。

算出每个怪物角度，可以使用 `c++` 的函数 `atan` 计算，对于负数要加上 $2\pi$，然后排序，二分出现的下标相见即可。

由于是顺时针，还要考虑绕一圈的情况，用怪物数量减去区间内的即可。

```cpp
#include <bits/stdc++.h>
#define int long long 
using namespace std;

inline int rd(){int x=0,f=1;char ch=getchar();while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}return x*f;}

int n, q;
int x[200005], y[200005];
long double deg[200005], srt[200005];

signed main() 
{
    n = rd(), q = rd();
    for (int i = 1; i <= n; i++)
        x[i] = rd(), y[i] = rd(), deg[i] = atan2l(y[i], x[i]), srt[i] = deg[i];
    sort(srt + 1, srt + n + 1);

    while (q--) 
    {
        int ia = rd(), ib = rd();
        long double a = deg[ia], b = deg[ib];

        if (a >= b) 
        {
            auto l = lower_bound(srt + 1, srt + n + 1, b);
            auto r = upper_bound(srt + 1, srt + n + 1, a);
            cout << (r - l) << '\n';
        } 
        else 
        {
            
            int cnt1 = upper_bound(srt + 1, srt + n + 1, a) - (srt + 1);
            int cnt2 = (srt + n + 1) - lower_bound(srt + 1, srt + n + 1, b);
            cout << cnt1 + cnt2 << '\n';
        }
    }
    return 0;
}
```

---

### 题解 11：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：xk2013（UID 998662）
- 发布时间：2026-01-25 18:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/n6bzeovb

题目传送门：[AT_abc442_e [ABC442E] Laser Takahashi](/problem/AT_abc442_e)

~~绿在哪，建议降橙。（逃）~~

赛时赤了四发没过，第五发过了，吃饱了。

:::info[前置知识]
- 【3】排序的基本概念；
- 【4】二分法。
:::

:::info[题意简述]
平面直角坐标系上有 $n$ 只怪物，$q$ 次询问，每次给出 $a, b$，求用激光眼从怪物 $a$ 转到怪物 $b$ 能闪瞎几只怪物。
:::

:::success[解题思路]{open}
首先把怪物 $(x, y)$ 视作直线 $(0, 0) - (x, y)$ 上的点，把每只怪物对应的直线按照与正 $x$ 轴之间的角度排序，这个可以用 `atan2(y, x)` 算。

然后我们似乎就可以直接记录排序前怪物 $a, b$ 的位置为 $pos_a$ 和 $pos_b$，然后询问时算之间有多少个怪物，分类讨论一下顺时针逆时针就做完了。

然后你发现你无法通过样例。

注意到一条直线可能对应多个怪物，而直接用怪物 $a, b$ 的位置可能无法计算和 $a, b$ 共直线的怪物。

因此我们处理出 $first_i$ 和 $last_i$，表示排序后和 $i$ 共直线的怪物的最前的一个和最后的一个。

然后似乎查询时只要把 $pos_a$ 替换成 $last_{pos_a}$，$pos_b$ 替换成 $first_{pos_b}$ 再分类讨论顺时针逆时针就做完了。

样例通过了。

但是你并没有通过。

原因是恶毒的出题人卡了 `atan2` 的精度，于是你把 $eps$ 调成了 $10^{-11}$。

怎么还是有两个点被卡了。

你把 `double` 开成 `long double`，把 `atan2` 换成 `atan2l`。

呃呃呃怎么还有一个点被卡了，恶毒的出题人。

把 $eps$ 扔了直接用 `==` 判等于！

好，我过了！

时间复杂度 $O(n \log_2 n + q)$，空间复杂度 $O(n)$，貌似比某些用二分的更优。
:::

::::info[完整代码]
提交记录：<https://atcoder.jp/contests/abc442/submissions/72724008>
:::warning{open}
看完上面再看这儿，不能只看这儿，更不能 Copy！
:::
```cpp
// Problem: E - Laser Takahashi
// Contest: AtCoder - JPRS Programming Contest 2026#1 (AtCoder Beginner Contest 442)
// URL: https://atcoder.jp/contests/abc442/tasks/abc442_e
// Memory Limit: 1024 MB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

#include <algorithm>
#include <cmath>
#include <cstdio>
#include <utility>

typedef long double ld; // 开 long double！！！
constexpr int N = 2e5 + 5;

int n, q, x, y, pos[N], first[N], last[N];
std::pair<ld, int> a[N];

int main(void)
{
	scanf("%d %d", &n, &q);
	
	for (int i = 1; i <= n; i++)
	{
		scanf("%d %d", &x, &y);
		a[i] = {atan2l(y, x), i}; // 记录原位置
	}
	
	std::sort(a + 1, a + 1 + n);
	a[0].first = 114514; // 防止 0° 判等
	a[n + 1].first = 1919810; // 防止 0° 判等

	for (int i = 1; i <= n; i++) // 处理 first 数组
	{
		if (a[i].first != a[i - 1].first) first[i] = i;
		else first[i] = first[i - 1];
	}
	
	for (int i = n; i >= 1; i--) // 处理 last 数组
	{
		if (a[i].first != a[i + 1].first) last[i] = i;
		else last[i] = last[i + 1];
	}
	
	for (int i = 1; i <= n; i++) pos[a[i].second] = i; // 记录 pos
	
	while (q--)
	{
		scanf("%d %d", &x, &y);
		
		int posx = pos[x], posy = pos[y]; // 注意不要修改原数组
		
		posx = last[posx];
		posy = first[posy];
		
		if (posx > posy) printf("%d\n", posx - posy + 1); // 顺时针
		else printf("%d\n", n - posy + 1 + posx); // 逆时针
	}
	
	#define _ 0
	return ~~(0^_^0);
	#undef _
}

```
::::
----------------------
这是本六年级蒟蒻小学生的第 38 篇题解，不喜可喷，但求你不要喷太猛了哦~
:::info[更新日志]
- 2026/01/25：初版。
:::

---

### 题解 12：糖糖题

- 作者：GY程袁浩（UID 566363）
- 发布时间：2026-01-25 17:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/iscvw0h7

偶遇神秘糖豆肌酸集合。拼尽全力无法通过。

我们考虑平面直角坐标系，将 $x$ 轴右边和在 $x$ 轴上的分成一部分（第一部分），其余为另一部分（第二部分）。

考虑第一部分将每个点与原点连线，考虑所有线段，当斜率递减的时候，是顺时针，那么我们可以通过将斜率排序再二分，通过容斥得到这一部分一段前缀或者后缀顺时针区间的答案。

第二部分也是类似，但是上述算法无法正确比较二三象限的大小关系，上诉算法我们期望第二象限的线在第三象限之后，然而按斜率排序后并非。为了能够把这个正负号处理了，我们将 $y$ 乘 $-1$。

然后你最后询问的时候需要讨论分为两个直线在同一个部分，不在同一个部分，以及直线重叠。这样来利用容斥来做就行了。

注意到还有一个弧度的做法非常简便，你可以去看看别人的题解。

至于精度你直接写个分数类好了，反正直接通分的话复杂度一样。注意分数类需要特判比较正无穷和负无穷的大小啊。然后由于不存在 $(0,0)$ 这种神秘东西，所以可以不用管。

[通过代码](https://atcoder.jp/contests/abc442/submissions/72751927)。

---

### 题解 13：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：Awakend_Wolf_Kng（UID 1817781）
- 发布时间：2026-01-25 15:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7x7qms71

这道题可以离散化，但是既然要旋转，我们可以把“角度”离散化，这里有三条路
- 弧度离散化；
- 角度离散化；
- 斜率离散化。

前两种离散化方式会面临一个问题：精度不够。所以只能用斜率离散化。

但是，这道题并没有结束，我们有以下几个问题
- 当 $y=0$，除法会出现未定义行为；
- 当 $x < 0$，$y < 0$，$x' > 0$，$y' > 0$ 且 $|x|=|x'|$，$|y|=|y'|$ 时，两边斜率计算一样。

所以，这里的斜率值已经不是正常的斜率值了，我们用“斜率值”来表示。

第一个问题非常好解决，当 $y=0$ 时按 $x$ 的值来分类即可。第二个问题解决方法就是记录 $(x,y)$ 在第几象限，但是，又有两个问题应运而生
- $y=0$ 时 $(x,y)$ 是第几象限；
- $x=0$ 时 $(x,y)$ 又是第几象限。

其实，这两个问题很好解决
- $x=0$ 时当 $y > 0$ 时是第一象限，否则是第三象限；
- $y=0$ 时当 $x > 0$ 时是第二象限，否则是第四象限。

以上情况 $(x,y)$ 的“斜率值”为 $0$。

那么 $x \neq 0$ 且 $y \neq 0$ 时该怎么样呢?

答：可以直接用象限的定义，判断 $(x,y)$ 是第几象限，但是若 $(x,y)$ 在第一、三象限时“斜率值”为 $\frac{x}{y}$，否则“斜率值”为 $-\frac{y}{x}$。

然后，我们可以进行排序，排序结束后每个点的“伪编号”为在这个点之前（包括这个点），“斜率值”与象限不同的点的个数，再按照题目要求输出即可。

代码中的问题请读者自行思考。
```cpp
#include<bits/stdc++.h>
#define double long double
using namespace std;
struct point{
    double deg;
    int xx;
    int rr;
    int id;
}p[200001],q[200001];
//请读者思考：这里为什么有两个数组，q数组有什么用
bool cmp(point a,point b){
    if(a.xx!=b.xx) return a.xx<b.xx;
    else if(a.deg<b.deg) return true;
    else return false;
}
int c[400001];//存储与第i个点(排序后)的相同角度值的个数
//请读者思考：为什么要开两倍空间
int main(){
    int n,m;
    cin>>n>>m;
    for(int i=1;i<=n;i++){
        int x,y;
        cin>>x>>y;
        double deg;
        int xx;
        double ax=x*1.0;
        double ay=y*1.0;
        if(y==0){
        	if(x>0) deg=0.0,xx=2;
        	else deg=0.0,xx=4;
        }
        else if(x==0){
        if(y>0) deg=0.0,xx=1;
        else deg=0.0,xx=3;
        }
        else{
        if(x>0){
        if(y>0){
        xx=1;
        deg=ax/ay;
        }
        else{
        xx=2;
        deg=(-ay)/ax;
        }
        }
        else{
        if(y>0){
        xx=4;
        deg=ay/(-ax);
        }
        else{
        xx=3;
        deg=ax/ay;
        }
        }
        }
        p[i].deg=deg;
        p[i].xx=xx;
        p[i].id=i;
        q[i]=p[i];
    }
    stable_sort(p+1,p+n+1,cmp);
int su=1;

for(int i=1;i<=n;i++){
    if(i>=2){
        if(p[i].deg!=p[i-1].deg||(p[i].xx!=p[i-1].xx)){
            su++;
//请读者自行理解su的意思
        }
    }
    q[p[i].id].rr=su;
    c[su]++;
}
for(int i=1;i<=su;i++) c[i+su]=c[i];
for(int i=1;i<=2*su;i++) c[i]+=c[i-1];
//请读者自行理解上面两行
    for(int i=1;i<=m;i++){
        int a,b;
        cin>>a>>b;
        int da=c[q[a].rr]-c[q[a].rr-1];
        int ca=q[a].rr;
        int db=c[q[b].rr]-c[q[b].rr-1];
        int cb=q[b].rr;    
        if(ca==cb){
            cout<<da;
        }
        else if(ca<cb){
            cout<<c[q[b].rr]-c[q[a].rr-1];
        }
        else{
            cout<<c[cb+su]-c[ca-1];
        }
        cout<<endl;
    }

}
```

---

### 题解 14：AT_abc442_e

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-01-25 11:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i7i9ymw8

~~神秘几何题，改到要猝死了。~~

## 做法

如果可以将点按照某种方式排序，每次查询就变成了计算之间点数量的问题了。

于是我们想到斜率（正切），但 $\tan(x)$ 的最小正周期是 $\pi$，基本的诱导公式告诉我们 $\tan(x)=\tan(x+\pi)$。

那么就将点分成 $4$ 类进行排序。

1. $A=\{(x,y)|x>0\}$；
2. $B=\{(x,y)|x=0,y>0\}$；
3. $C=\{(x,y)|x<0\}$；
4. $D=\{(x,y)|x=0,y<0\}$。

题目保证不出现 $(0,0)$。

每个集合内按照正切函数升序排序，集合之间再按照 $A,B,C,D$ 的顺序合并。

那么就得到了一个从 $y$ 轴的负半轴开始（不包含），逆时针按顺序回到$y$ 轴的负半轴（包含）。

然后存一下每个点的在序列中第一个等于自己的位置，在找到最后一个等于自己的位置。

注意：当且仅当 $x_a\cdot x_b>0,y_a\cdot>y_b>0,x_a\cdot y_b=x_b\cdot y_a$ 时才认为 $(x_a,y_a)=(x_b,y_b)$。

然后每次查询即可。

## 代码
::::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+10;
int n,T,tot[N],totw[N];
long double x[N],y[N];
int W(int x,int y)
{
    if(x>0 && y>=0)return 1;
    if(x>0 && y<0)return 4;
    if(x<0 && y<=0)return 3;
    if(x<0 && y>0)return 2;
    return 5;
}
const long double Exp=1e-19;
long double tn[N];
int gc(int a,int b) {
	return b==0?a:gc(b,a%b);
}
signed main()
{
    ios::sync_with_stdio(0);
    cout.tie(0);
    cin.tie(0);
    cin>>n>>T;
    for(int i=1;i<=n;i++)
    {
        cin>>x[i]>>y[i];
		int ggcd = gc(abs(x[i]), abs(y[i]));
		x[i] /= ggcd, y[i] /= ggcd;
    }
    vector<pair<long double,int> >f;
    vector<int>f_;
    vector<pair<long double,int> >g;
    vector<int>g_;
    
    for(int i=1;i<=n;i++)
    {
        if(x[i]==0)
        {
            if(y[i]>0)f_.push_back(i);
            else g_.push_back(i);
            continue;
        }
        tn[i]=y[i]/x[i];
        if(W(x[i],y[i])==2||W(x[i],y[i])==3)g.push_back({tn[i],i});
        else  f.push_back({tn[i],i});
    }
    sort(f.begin(),f.end());
    sort(g.begin(),g.end());
    int p=0,q=0;
    for(int i=0;i<f.size();i++)
    {
        while(p+1<f.size() && f[p+1].first==f[i].first)p++;
        while(q<i && f[i].first>f[q].first)q++;
        tot[f[i].second]=q;
        totw[f[i].second]=p+1;
    }
    for(int i=0;i<f_.size();i++)
    {
        totw[f_[i]]=f.size()+f_.size();
        tot[f_[i]]=f.size();
    }
    p=0,q=0;
    for(int i=0;i<g.size();i++)
    {
        while(p+1<g.size() && g[p+1].first==g[i].first)p++;
        while(q<i && g[i].first>g[q].first)q++;
        tot[g[i].second]=q+f.size()+f_.size();
        totw[g[i].second]=p+f.size()+1+f_.size();
    }
    for(int i=0;i<g_.size();i++)
    {
        totw[g_[i]]=n;
        tot[g_[i]]=f.size()+f_.size()+g.size();
    }

    while(T--)
    {
        int a,b;
        cin>>a>>b;
        int r=totw[a];
        int l=tot[b];
        if(r<=l)
        {
            cout<<(n-l)+r<<"\n";
        }
        else
        {
            cout<<r-l<<"\n";
        }
    }
    return 0;
}
```
::::

---

### 题解 15：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：yisit（UID 1340395）
- 发布时间：2026-01-25 10:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jo7wq6px

计算几何好题，[双倍经验](https://www.luogu.com.cn/problem/P7133)。

这里推荐 2 种做法。

## first

对于每一个点求出斜率 $k$，然后用反三角函数求出角度，然后二分即可。

## second

然而我这样的 czs 是不配用高中知识的，然而用象限也可以做。

设 $x$ 轴为起点，逆时针升序排序：

- 如果在不同象限，那么象限按顺序 $1,2,3,4$ 排序。
- 否则比较斜率即可。

注意到每个象限的角度都是从小到大的，为避免精度问题可以采用乘法。

设这两个点为 $(x_1,y_1)$ 与 $(x_2,y_2)$，它们的斜率分别为 $k_1=\frac{y_1}{x_1}$ 与 $k_2=\frac{y_1}{x_1}$，比较函数就是 $k_1<k_2$。

由于 $x,y$ 永远同号，就可以直接去分母，变成 $x_2 y_1<x_1 y_2$，然后二分即可。

[AC 记录](https://atcoder.jp/contests/abc442/submissions/72743924)

## 代码
```cpp
//#pragma GCC optimize(2)
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define re register
#define lb long double
#define il inline
#define endl '\n'
#define ull unsigned long long
#define llt __int128
#define gcd(x,y) __gcd(x,y)
#define lcm(x,y) ((x)*(y)/(gcd(x,y))) 
#define IOS ios::sync_with_stdio(0);cin.tie(0);cout.tie(0); 
#define fff(a) freopen(a".in","r",stdin);freopen(a".out","w",stdout);
#define ls (k<<1)
#define rs (k<<1|1)
#define umap unordered_map
#define uset unordered_set
#define mmap multimap
#define mset multiset
#define pb push_back
#define pii pair<int,int>
#define pll pair<long long,long long>
#define psi pair<string,int>
#define psl pair<string,long long>
#define gc getchar
#define numpy(a,n) a+1,a+n+1
#define fi first
#define copy(a,b) memcpy(a,b,sizeof(a))
#define se second
#define clr(a) memset(a,0,sizeof(a))
#define mem(a,v)	memset(a,v,sizeof(a))
#define lowbit(x) (x&(-x))
#define all(s) s.begin(),s.end()
#define mkp make_pair
#define maxi INT_MAX
#define maxl LONG_LONG_MAX
#define mini INT_MIN
#define minl LONG_LONG_MIN
#define dis(x1,y1,x2,y2) (sqrt(abs(x1-x2)*abs(x1-x2)+abs(y1-y2)*abs(y1-y2)))
#define debug(x) cerr<<#x<<"="<<(x)<<'\n' 
#define hmod 212370440130137957ll
#define sss "-------------------------------------------------"
//-----------------------------------------------------------------------------
const int N=2e5+10;
int n,Q,pos[N];
//象限函数，为了方便将边界分别归于第1、3象限 
int op(int x,int y){
	if(x>=0&&y>=0) return 1;
	if(x<0&&y>0) return 2;
	if(x<=0&&y<=0) return 3;
	return 4;
}
struct node{
	long long x,y,id;
	bool operator < (const node &s) const{
		if(op(x,y)==op(s.x,s.y)) return s.x*y<x*s.y;
		return op(x,y)<op(s.x,s.y);
	}
}a[N];
signed main(){
//	fff("");
//	IOS
	cin>>n>>Q;
	for(int i=1;i<=n;i++) scanf("%lld%lld",&a[i].x,&a[i].y),a[i].id=i;
	sort(a+1,a+n+1);
	for(int i=1;i<=n;i++) pos[a[i].id]=i;
	while(Q--){
		int A,B;
		scanf("%d%d",&A,&B);
		int l=lower_bound(a+1,a+n+1,a[pos[B]])-a;
		int r=upper_bound(a+1,a+n+1,a[pos[A]])-a-1;
		if(l<=r) printf("%d\n",r-l+1);
		else printf("%d\n",n-l+1+r);
	}
	return 0;
}
```

---

### 题解 16：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：AyBestEverBy（UID 513746）
- 发布时间：2026-01-25 10:15
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/3mjlmy9l

考场上调了半天，思路很简单，代码很复杂。  
## 思路
思路很明确，将所有怪物按顺时针排个序，再记录一下位置，算一下每一次给的两只怪物之间的怪物数量即可。  
关键就在于排序这一步。首先我的想法是按斜率排序，但很明显，当 $x=0$ 的时候就会有问题。于是我先将所有怪物分成八个区块，四个象限和两条坐标轴的正负半轴，排序函数里面，先把把各区域顺时针转一遍按区域排个序，这样就不会出现 $x=0$ 无法计算斜率的情况。而且，在这种情况下，对于每一个区域只需要按照斜率从大到小排序即可。  
这时候计算斜率还有一个问题：精度问题。很显然，$x,y$ 最大可以到达 $10^9$，这个时候除法的精度就会出很大问题。所以我们就用另一个方案：叉积。  
什么意思呢？  
比如说我们两个怪物在同一象限内，一个在 $(x_1,y_1)$，另一个在 $(x_2,y_2)$，我们按斜率大到小排序，就像下面这个式子：
$$\frac{y_1}{x_1} \gt \frac{y_2}{x_2}$$
通过我们小学就学过的交叉相乘，可以得到：
$$y_1 \times x_2 \gt x_1 \times y_2$$
而且这种情况下，由于两个怪物在同一象限，所以中间的符号不会因为正负性而修改。  
这之后还有一个小问题，就是我们排完序之后，给定两个位置，问它们之间的怪物数量，我们不能直接计算它们的下标差。因为斜率可能相等，所以我们要找到跟它斜率相等的最前面和最后面的下标，这个通过递推预处理可以很快解决。  
最后，由于是顺时针旋转，所以如果给定的两个位置前一个位置在后一个的后面，就需要越过数组末尾回到数组开头进行计算。  
所以这道题思路很明确，但是思路出来后又会有一堆问题需要解决，是个蛮麻烦的题。  
## AC code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=2e5+5;
int n,q;
pair<pair<int,int>,int> a[maxn];//前面的pair<int,int>是坐标，后面是在原数组位置
int b[maxn],lst[maxn],nxt[maxn];
int t(pair<int,int> node){
	if(node.first<0&&node.second<0)return 0;//计算所在区域
	if(node.first<0&&node.second==0)return 1;
	if(node.first<0&&node.second>0)return 2;
	if(node.first==0&&node.second>0)return 3;
	if(node.first>0&&node.second>0)return 4;
	if(node.first>0&&node.second==0)return 5;
	if(node.first>0&&node.second<0)return 6;
	if(node.first==0&&node.second<0)return 7;
}
bool cmp(pair<pair<int,int>,int> xx,pair<pair<int,int>,int> yy){
	pair<int,int> x=xx.first,y=yy.first;
	int tx=t(x),ty=t(y);//先按照区域排序
	if(tx!=ty)return tx<=ty;
	int t=tx;
	if(t==0||t==4||t==6||t==2)return 1ll*x.second*y.first>1ll*x.first*y.second;//叉积排序
	if(t==1||t==5)return x.second<y.second;
	if(t==3||t==7)return x.first<y.first;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>q;
	for(int i=1;i<=n;i++){
		cin>>a[i].first.first>>a[i].first.second;a[i].second=i;
	}
	sort(a+1,a+n+1,cmp);
	for(int i=1;i<=n;i++){
		b[a[i].second]=i;//计算每一个原怪物位置i的新数组中下标
	}
	for(int i=1;i<=n;i++){
		nxt[i]=i;lst[i]=i;
	}
	for(int i=2;i<=n;i++){
		if(t(a[i].first)==t(a[i-1].first)&&1ll*a[i].first.second*a[i-1].first.first==1ll*a[i-1].first.second*a[i].first.first)lst[i]=lst[i-1];
	}
	for(int i=n-1;i>=1;i--){
		if(t(a[i].first)==t(a[i+1].first)&&1ll*a[i].first.second*a[i+1].first.first==1ll*a[i+1].first.second*a[i].first.first)nxt[i]=nxt[i+1];
	}//nxt和lst递推预处理同斜率开始和结束下标
	while(q--){
		int l,r;
		cin>>l>>r;
		l=lst[b[l]];
		r=nxt[b[r]];
		if(l<=r)cout<<r-l+1<<endl;//正常计算
		else cout<<n-l+r+1<<endl;//越过数组末尾
	}
	return 0;
}
```

---

### 题解 17：题解：AT_abc442_e [ABC442E] Laser Takahashi

- 作者：ljk8886（UID 809979）
- 发布时间：2026-01-25 12:35
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/qwoccfx1

我们处理出每个点和原点所在 **射线** 的斜率，如果在 $y$ 轴上，就赋值成无穷大。同时，我们处理出每个点所在的象限，特别地，若在坐标轴上，我们就假设在某一个象限内，例如在 $y$ 轴的正半轴上，就令它在第一象限。

然后，我们以象限为第一关键字，以斜率为第二关键字排序，这样我们扫一遍，处理出从每一个点开始转到 $x$ 轴正半轴能经过多少个点（不算自己这条线）。

最后，询问时，将两个经过的点数相减再加上起点的 **射线** 经过的点数即可。

可能是我实现比较奇怪，要开 `__float128` 才能过。

```cpp
#include <bits/stdc++.h>
#define ft first
#define sd second
#define endl '\n'
#define pb push_back
#define md make_pair
#define gc() getchar()
#define pc(ch) putchar(ch)
#define umap unordered_map
#define pque priority_queue
using namespace std;
typedef double db;
typedef long long ll;
typedef unsigned long long ull;
typedef __int128 bint;
typedef pair<int, int> pii;
typedef pair<pii, int> pi1;
typedef pair<pii, pii> pi2;
const ll INF = 0x3f3f3f3f;
inline ll read()
{
	ll res = 0, f = 1;
	char ch = gc();
	while (ch < '0' || ch > '9') f = (ch == '-' ? -1 : f), ch = gc();
	while (ch >= '0' && ch <= '9') res = (res << 1) + (res << 3) + (ch ^ 48), ch = gc();
	return res * f;
}
inline void write(ll x)
{
	if (x < 0) x = -x, pc('-');
	if (x > 9) write(x / 10);
	pc(x % 10 + '0');
}
inline void writech(ll x, char ch) { write(x), pc(ch); }
typedef __float128 ldb;
const int N = 2e5 + 5;
struct node {
	int x, y;
	ldb slope;
	int q, id;
	int cnt;
} a[N];
map<pair<ldb, int>, int> mp; // 一条射线经过的点数
bool cmp1(node x, node y) { return x.q == y.q ? x.slope < y.slope : x.q < y.q; }
bool cmp2(node x, node y) { return x.id < y.id; }
int main()
{
	int n = read(), q = read();
	for (int i = 1; i <= n; i++)
	{
		a[i].x = read(), a[i].y = read();
		a[i].id = i;
		if (a[i].x == 0) a[i].slope = INF;
		else a[i].slope = 1.0 * (ldb)a[i].y / a[i].x;
		if (a[i].x == 0)
		{
			if (a[i].y > 0) a[i].q = 1;
			else a[i].q = 3;
		}
		else if (a[i].y == 0)
		{
			if (a[i].x > 0) a[i].q = 4;
			else a[i].q = 2;
		}
		else
		{
			if (a[i].x > 0)
			{
				if (a[i].y > 0) a[i].q = 1;
				else a[i].q = 4;
			}
			else
			{
				if (a[i].y > 0) a[i].q = 2;
				else a[i].q = 3;
			}
		}
		mp[md(a[i].slope, a[i].q)]++;
	}
	sort(a + 1, a + n + 1, cmp1);
	for (int i = 1; i <= n; i++)
	{
		if (a[i].slope == a[i - 1].slope && a[i].q == a[i - 1].q)
		{
			a[i].cnt = a[i - 1].cnt;
			continue;
		}
		a[i].cnt = i - 1;
	}
	sort(a + 1, a + n + 1, cmp2);
	while (q--)
	{
		int x = read(), y = read();
		int ans = a[x].cnt - a[y].cnt;
		if (ans < 0) ans += n;
		ans += mp[md(a[x].slope, a[x].q)];
		writech(ans, '\n');
	}
	return 0;
}

```

---

