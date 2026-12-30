# AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 难度：提高+/省选−（difficulty=4）
- 标签：二分, 双指针 two-pointer, 极角排序
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc481_e

## 题目描述

在平面直角坐标系 $xOy$ 上，有 $N$ 颗星星，第 $i$ 颗星星由坐标 $(X_i, Y_i)$ 表示。

现在从原点画一条线，使其不经过任何星星。在被这条线分割的平面的两个区域中任选一个，现在求在该选取区域中星星的最多数量。

你有 $T$ 组测试数据，你需要解决每一组数据。

## 输入格式

从标准输入中读入数据，格式如下：
> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

对于每一组测试数据，输入格式如下：
> $N$  
> $X_1\ Y_1$  
> $X_2\  Y_2$  
> $\vdots$  
> $X_N\ Y_N$

## 输出格式

输出 $T$ 行，第 $i$ 行应该包含第 $i$ 组测试数据的答案。

## 样例

### 样例输入 #1

```text
3
4
2 1
2 -1
-1 2
-2 -3
3
1 0
2 1
3 -2
20
351656128 486890400
43833334 189818465
244758369 410609525
82390518 959687989
37964139 450230904
-27725133 788196612
392638907 -544184247
-305242056 -60014958
-928747557 460755669
-415081310 638281062
307908966 -865172261
580339611 459847409
42654321 -744472144
-286500328 34461456
-874976232 -245368444
462187336 508372206
-229275227 74979882
-180126519 740406850
877877433 -211582842
256315745 -928285605
```

### 样例输出 #1

```text
3
3
15
```

## 提示

### 样例 1 解释
在第 $1$ 组测试数据中，如果你画的直线是 $y = -x$ 并选择了包含第 $1$ 颗星星的区域，那个区域将包含 $1$、$2$、$3$ 号星星。这个区域不可能包含所有 $4$ 颗星星，所以答案为 $3$。

在第 $2$ 组测试数据中，如果你画的直线是 $x = 0$ 并选择它右边的区域，所有星星都被包含进了该区域。

### 数据范围
- $ 1 \le T \le 2 \times 10^5 $
- $ 1 \le N \le 2 \times 10^5 $
-  $ \sum N \le 2 \times 10^5 $ 
- $ -10^9 \le X_i,Y_i \le 10^9 $
- $ (X_i,Y_i) \ne (0,0) $
- $ (X_i,Y_i) \ne (X_j, Y_j) ~ (i \ne j) $
- 没有两颗不同的星星会与原点共线。
- 输入的数据皆为整数。

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：Sum_Fpy（UID 1436148）
- 发布时间：2026-10-25 20:36
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/l3dqd0ug

题目钦定了不会存在两个点与原点三点共线的情况。我们考虑转化一下题意。从每个点作为起点开始，朝一个方向扫一圈，能扫到最远的地方，且扫过的弧度小于半圆弧，也就是小于 $\pi$，此时扫过的点就是从这个点作为起点的我们要求的最大值。发现刚好满足条件，大概长这样吧，~~我坐标轴画反了~~：

![](https://cdn.luogu.com.cn/upload/image_hosting/smet54qv.webp)

显然是每个点排个序，然后环上求答案，直接复制一倍加双指针。至于这个弧度怎么判断，直接调用三角函数来求反正切和 $\pi$，用反正切差值来判断弧度，不知道的可以去搜。然后按照上面的想法模拟就行了，注意复制完的后一半要给他的反正切值加上个 $2\pi$，因为已经扫了一圈了，具体看代码。

```cpp
#include<bits/stdc++.h>
#define il inline
#define ll long long
#define ld long double
using namespace std;
#define rep(x,l,r) for(int x=l;x<=r;++x)
#define per(x,l,r) for(int x=l;x>=r;--x)
il ll read(){
	ll f=1,k=0; char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9'){k=(k<<1)+(k<<3)+(c^48);c=getchar();}return f*k;
}
const int N=2e5+10;
const ld s=acosl(-1.0L);
struct node{
	ll x,y;
	ld ang;
}a[N*2];
il bool cmp(node a,node b){
	return a.ang<b.ang;
}
int main(){
	int T=read();
	while(T--){
		int n=read();
		rep(i,1,n){
			a[i].x=read();
			a[i].y=read();
			a[i].ang=atan2l(a[i].y,a[i].x);
		}
		sort(a+1,a+n+1,cmp);
		rep(i,1,n) a[i+n]=a[i],a[i+n].ang+=2.0*s; 
		int ans=0,r=1;
		rep(l,1,n){
		    while(r<l+n&&(a[r].ang-a[l].ang<s)) r++;
		    ans=max(ans,r-l);
		}
		printf("%d\n",ans);
	} 
	return 0;
}

```

---

### 题解 2：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：yuxuant（UID 1594117）
- 发布时间：2026-10-26 12:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/50nc9ogw

## AT_abc481_e [ABC481E] Most Brilliant Starry Sky 题解

[传送门](https://www.luogu.com.cn/problem/AT_abc481_e)

### 题目大意
---

平面上有 $n$ 个点，现在要从原点画一条线，问最多能切出多少个点。

### 思路
---

得到 $n$ 个点后，容易想到先求出每一个点的极角。只需要求出排序后

接下来可以枚举每一个点，再二分求出它旋转 $180$ 度后能够到达哪一个点。

~~但是我不太会写二分~~我这里使用的是双指针。左指针从 $1$ 到 $n$，表示所选区间的左端点。

### 代码

先说细节。

由于这些角度本质是一个环，所以我这里把数组复制一遍粘在后面（要加 $2\pi$），允许右指针移动到 $2n$。

时间复杂度主要在排序的 $O(n\log n)$，可以通过。

下面是简单的代码。
```cpp
#include<bits/stdc++.h>
using namespace std;
int n;
long double a[400005],pi=acosl(-1.0L);  //acosl(-1.0L)计算π，顺手用了long double
void solve()
{
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        int x,y;
        cin>>x>>y;
        long double t=atan2l((long double)y,(long double)x);  //atan2l计算角度
        a[i]=t;
    }
    sort(a+1,a+n+1);
    for(int i=n+1;i<=n*2;i++) a[i]=a[i-n]+2*pi;  //复制一遍
    int ans=0;
    for(int l=1,r=1;l<=n;l++)
    {
        while(a[r]-a[l]<pi&&r<=n*2) r++;  //移动右指针
        ans=max(ans,r-l);  //在这里不是r-l+1，因为我们多移动了一位
    }
    cout<<ans<<endl;
}
int main()
{
    int T;cin>>T;
    while(T--) solve();
    return 0;
}
```

---

### 题解 3：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：tinohil（UID 773502）
- 发布时间：2026-10-25 22:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/68ilbqh3

不难想出扫面线思想，使直线绕着源点转一圈，不断检查固定一侧的星星数量，找到最优解。

那么我们需要把每个点的极角从小到大进行一个排序，这样可以使每个点的极角大小按顺序排列具有单调性。于是可以使用双指针维护当前有在直线一侧的点。

关于极角大小的排序，以及双指针的维护，可以使用叉积判断点之间的位置关系。

所以就做完啦！

如果你不会叉积，毛遂自荐一下我留下的一篇[博客](https://billhqh9.blog.csdn.net/article/details/161525427)。或者你可以选择 [OI Wiki](https://oi-wiki.org/geometry/2d/#%E5%88%A4%E6%96%AD%E4%B8%80%E4%B8%AA%E7%82%B9%E5%9C%A8%E7%9B%B4%E7%BA%BF%E7%9A%84%E5%93%AA%E8%BE%B9)。

另外我的代码是按照不同的两个点可能与源点共线来处理的（没认真审题），所以多出了一些边界细节。但其实这些边界不重要，题目保证了不存在任何两个不同的点与源点共线。

::::info[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
namespace IOasdfghjkl {
    char buf[1 << 22], *b1 = buf, *b2 = buf;
    char gc() {
        (b1 == b2) && (b2 = (b1 = buf) + fread(buf, 1, 1 << 22, stdin));
        return b1 == b2 ? '\n' : *b1++;
    }
}  // namespace IOasdfghjkl
void read() {}
template <typename T, typename... Args>
void read(T& nu, Args&... rest) {
    nu = 0;
    bool sign = 0;
    char ch = IOasdfghjkl::gc();
    while (ch < '0' || ch > '9') ch == '-' ? sign = 1 : 0, ch = IOasdfghjkl::gc();
    while (ch >= '0' && ch <= '9') nu = nu * 10 + ch - 48, ch = IOasdfghjkl::gc();
    sign && (nu = -nu);
    read(rest...);
}
typedef long long ll;
const int maxn = 2e5 + 5;
ll cross(int x1, int y1, int x2, int y2) {
    return 1ll * x1 * y2 - 1ll * x2 * y1;
}
struct point {
    int x, y;
} a[maxn * 2];
int cmd(point A, point B) {
    bool upA = (A.y > 0) || (A.y == 0 && A.x > 0);
    bool upB = (B.y > 0) || (B.y == 0 && B.x > 0);
    if (upA != upB) return upA ? 1 : -1;
    ll cr = cross(A.x, A.y, B.x, B.y);
    if (cr > 0) return 1;
    if (cr < 0) return -1;
    return 0;
}
int main() {
    int t, n;
    read(t);
    while (t--) {
        read(n);
        for (int i = 1; i <= n; ++i) read(a[i].x, a[i].y);
        sort(a + 1, a + 1 + n, [](point A, point B) {
            return cmd(A, B) > 0;
        });
        for (int i = 1; i <= n; ++i)
            a[i + n] = a[i];
        int ans = 0;
        for (int l = 1, r = 1; l <= n; ++l) {
            r = max(l + 1, r);
            while (r <= n * 2 && (cross(-a[l].x, -a[l].y, a[r].x, a[r].y) < 0 || cmd(a[l], a[r]) == 0) && r <= l + n - 1)
                ++r;
            ans = max(ans, r - l);
        }
        printf("%d\n", ans);
    }
    return 0;
}
```
::::

---

### 题解 4：ABC481E ！？角角？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-10-25 09:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/e0xkkwj5

一上来肯定是先对每个点 $(x_i,y_i)$ 进行极角排序。因为题目中保证了任意两点和 $(0,0)$ 不共线，所以我们可以再创建 $N$ 个虚拟点 $(-x_i,-y_i)$，让它们跟原来的 $N$ 个点一起极角排序。然后，套路地把这 $2N$ 个点复制一份，然后跑双指针。
:::info[极角排序的方法]
- 我们可以把平面分成两个半平面，其角度范围分别为 $[0,\pi)$ 和 $[\pi,2\pi)$。比较两个点 $(x_1,y_1),(x_2,y_2)$ 时，如果半平面不同，则在上半平面的排在前面。
- 如果半平面相同，则如果叉积 $x_1y_2-x_2y_1>0$，说明 $(x_1,y_1)$ 所在的过原点直线与 $(x_2,y_2)$ 所在的过原点直线之间的夹角是逆时针旋转，所以 $(x_1,y_1)$ 应当排在 $(x_2,y_2)$ 前面。
:::
时间复杂度 $\Omicron(N\log N)$，可以通过。

:::success[[Submission](https://atcoder.jp/contests/abc481/submissions/80318281) & Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
const int N=8e5+10;
struct nod{
	int x,y,val;
}a[N],b[N];
int half(nod p){
	if(p.y>0||(p.y==0&&p.x>=0))return 0;
	return 1;
}
int cros(nod aa,nod bb){
	return aa.x*bb.y-aa.y*bb.x;
}
bool cmp(nod aa,nod bb){
	int ha=half(aa),hb=half(bb);
	if(ha!=hb)return ha<hb;
	return cros(aa,bb)>0;
}
int t,n,cnt;
signed main(){
	cin>>t;
	while(t--){
		cin>>n;cnt=0;
		for(int i=1,x,y;i<=n;i++){
			cin>>x>>y;
			a[++cnt]={x,y,1};
			a[++cnt]={-x,-y,-1};
		}
		sort(a+1,a+cnt+1,cmp);
		int ans=0;
		for(int i=1;i<=cnt;i++)a[cnt+i]=a[i];
		int br=1,tot=0;
		for(int i=1;i<=2*cnt;i++){
			br=max(br,i);
			if(a[i].val==-1)continue;
			while(br<=2*cnt&&(!(a[i].x==-a[br].x&&a[i].y==-a[br].y))){
				if(a[br].val==1)tot++;
				br++;
			}
			if(br>2*cnt)break;
			ans=max(ans,max(tot,n-tot));
			tot--;
		}cout<<ans<<"\n";
	}
	return 0;
}


```
:::

---

### 题解 5：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：FlowerAccepted（UID 1023732）
- 发布时间：2026-10-24 22:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6kmags9v

## 0x00 前言

:::success[本题解附赠预制交互画板]{open}
见「思路」底部，不明白的随时看、自己用这个工具探究。
:::

庆祝第一次差不多进前 1/10。

## 0x01 思路
一看题，显然和我们的初中数学有瓜葛。

用正比例函数的思想看待这条直线，由于线不能穿过点（过了也不会更优），于是每个点必然归属于被直线分割的两部分之一，所以可以不考虑竖线情况。

于是我们把平面分成了线上面和线下面两部分，记**下方**点的数量为 $\operatorname{cnt1}$，**上方**点的数量为 $\operatorname{cnt2}$（不明白的话看画板）。

考虑 $\forall (x, y) \notin y$ 轴，过此点的正比例函数斜率为 $k=\frac{y}{x}$。

接着考虑先钦定直线斜率 $-\infty$，于是在 $y$ 轴左侧的全部点和 $y$ 轴**负**半轴上的点都在直线下方，$y$ 轴右侧的全部点和 $y$ 轴**正**半轴上的点都在直线上方。

随后，对所有点的 $k=\frac{y}{x}$ 进行从小到大排序，记录每个点与 $y$ 轴方位关系：$\operatorname{sec}$。  
该值为 $0$ 表示在 $y$ 轴上；  
$1$ 表示在 $y$ 轴左侧，随 $k$ 增加而会从直线下方跑到上方；  
$2$ 表示在 $y$ 轴右侧，随 $k$ 增加而会从直线上方跑到下方。

注意这里的 $\operatorname{sec}$ 不是三角正割函数 $\sec$，而是来自 “section”。

按排序后的顺序对点处理，因为没有与原点共线之二点，所以一次只需处理一个点且无需判断共线。

处理到一个点时，  
如果这个点在 $y$ 轴上，直接跳过。  
如果这个点的 $\operatorname{sec}$ 值为 $1$（左），则将下方点数量 $\operatorname{cnt1}$ 减一，上方点数量 $\operatorname{cnt2}$ 加一；  
如果这个点的 $\operatorname{sec}$ 值为 $2$（右），则将下方点数量 $\operatorname{cnt1}$ 加一，上方点数量 $\operatorname{cnt2}$ 减一。

这样顺次处理完所有点，实时记录 $\operatorname{chmax\{\operatorname{ans}, {\small\{}\operatorname{cnt1}, \operatorname{cnt2}{\small\}}\}}$ 即可。

**注意浮点精度问题。** 我是直接上的 `long double`。

如果还是不放心，可以存储点的 $x,y$ 坐标，排序的时候传入比较器 $[y_1x_2<y_2x_1]$，使用 `long long` 或者 `__int128_t`。但是由于不等式乘负数要变号，这样需要对两个值的正负进行分类讨论，不方便。

:::info[为什么 `long double` 理论上是对的？]
评测机上 `long double` 可以存储 $64$ 位有效二进制数，**相对**精度 $\varepsilon \approx 2^{-64} \approx 1.4\times 10^{-19}$，如果比值较小甚至可以通过科学记数法省掉前导零。

设两个最简分数 $\dfrac{p}{q},\dfrac{r}{s}$，$p,q,r,s \in [1,10^9]$

$\left|\frac{p}{q}-\frac{r}{s}\right|=\frac{|ps-rq|}{qs}\ge \frac{1}{qs}\ge \frac{1}{10^{18}}=10^{-18}\gg 2^{-64}$，比最小临界值还要大一个数量级，所以完全够用。
:::

### **交互画板地址：https://www.desmos.com/calculator/lssytcgajm**

## 0x02 代码

```cpp line-numbers
#include "bits/stdc++.h"
using namespace std;
#define ch(opt, tar, ...) (tar = opt({tar, __VA_ARGS__}))
#define inlfc __attribute__((always_inline)) inline
#define isz(x) ((int)x.size())
typedef long double ld;

struct Point { ld k; int sec; };
// struct Point { ll x, y; };

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    int T;
    cin >> T;
    while (T --) {
        int n, cnt1 = 0, cnt2 = 0, ans;
        cin >> n;
        vector<Point> a(n + 1);
        for (int i = 1; i <= n; i ++) {
            int x, y;
            cin >> x >> y;
            auto &[k, sec] = a[i];
            k = ld(1) * y / x; // 过点直线之斜率
            if (x != 0) { // 不在 y 轴
                if (x < 0) { cnt1 ++; sec = 1; } // 下方
                if (x > 0) { cnt2 ++; sec = 2; } // 上方
            } else {
                if (y < 0) cnt1 ++; // 下方
                else cnt2 ++; // 上方
            }
        }
        ans = max(cnt1, cnt2);
        sort(a.begin() + 1, a.end(), [&](Point p, Point q) { return p.k < q.k; });
        for (int i = 1; i <= n; i ++) {
            auto &[k, sec] = a[i];
            if (!sec) continue; // y 轴上
            if (sec == 1) { cnt1 --; cnt2 ++; } // 从下来到上面
            if (sec == 2) { cnt1 ++; cnt2 --; } // 从上掉到下面
            ch(max, ans, cnt1, cnt2);
        }
        cout << ans << '\n';
    }
    return 0;
}

```

## 0x03 复杂度。

依旧瓶颈在内省排序，时间复杂度 $\mathcal O(\sum n\log n)$，空间复杂度 $\mathcal O(\sum n)$。

---

### 题解 6：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：zwenqiyu（UID 1435024）
- 发布时间：2026-10-25 18:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3wsidakg

## 题意简述

在坐标系中给出 $n$ 个点，你可以选一条**过原点但不经过任何点**的直线，并在这条直线的两侧中选一侧，问所选区域最大可能包含多少个点。

## 题目分析

答案选的肯定是按照点与原点连线和坐标轴的角度排序后的一段区间，并且角度最大的那条线和角度最小的那条线的夹角应当小于 $180^{\circ}$。

那就排序后双指针扫一遍即可，因为固定左端点时，如果右端点还能扩展肯定是要扩展的。

处理夹角可以直接用向量的叉乘的正负判断角度是否超过 $180^{\circ}$。

注意有可能答案取到排序后的数组的前一段和后一段，因为他们在几何意义上是相邻的，所以需要倍长一遍数组，使他们在数组里相邻可以被取到。

时间复杂度是线性的。

::::success[Code]
```cpp
const int N=400005;
int n;
struct node{
	ll x,y;
}o[N];
ll crs(node x,node y){ return x.x*y.y-x.y*y.x; }
int ban(node x){ return x.y>0||(x.y==0&&x.x>0); }
bool cmp(node x,node y){ if(ban(x)!=ban(y)) return ban(x)<ban(y); return crs(x,y)>0; }
void solve(){
	n=read();
	for(int i=1;i<=n;i++) o[i].x=read(),o[i].y=read();
	sort(o+1,o+n+1,cmp);
	for(int i=1;i<=n;i++) o[i+n]=o[i];
	n<<=1;
	int r=1,ans=0;
	for(int l=1;l<=n;l++){
		r=max(l,r);
		while(r<n&&crs(o[l],o[r+1])>0) r++;
		ans=max(ans,r-l+1);
	}
	cout<<ans<<'\n';
}
```
::::

---

### 题解 7：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：Hkb150429_1（UID 432226）
- 发布时间：2026-10-26 19:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d9227it4

## 题意

以原点 $O$ 为观察点，每个点 $p_i$ 对应一个方向（极角）。统计“从某个方向逆时针（或顺时针）扫 $180^\circ$ 能覆盖多少点”。

## 思路

### 问题变化

我们可以把它们看作一个个从零点出发的向量：

![](https://cdn.luogu.com.cn/upload/image_hosting/5evmywdw.webp)

接着问题就变成了：我们有许多向量，求从某个向量开始逆时针扫 $180^\circ$ 经过几个向量。（顺时针和逆时针差不多，都能做，但下面公式不可用。）

### 重点思路

我们回顾一下关于向量积的知识。

![图片来自百度百科](https://cdn.luogu.com.cn/upload/image_hosting/0hbhoeh4.webp)

当 $a \times b > 0$，$\sin \theta > 0$，则 $b$ 在 $a$ 逆时针一侧。

这正是我们想要的，我们可以按这个叉积来排序。

但是直接排序会出现问题，例如当 $A = ( -1 , 1 )$，极角为 $135^\circ$；$B = ( 1 , 0 )$，极角为 $0^\circ$；程序误以为 $A$ 在 $B$ 后，所以不能直接用。

注意到，$180^\circ = 0.5 \times 360^\circ$，所以我们可以划分为上半和下半来排序，像分治一样（不完全是），最后合并。

### 求解

我们总不能绕圈来找，所以要破环成链，把它整个数组拉成两倍的环。

我们为了省时，我们可以用双指针来找，例如从第 $i$ 个点到第 $j$ 个点，必须满足 $j < 1 + n$，不然被套圈，还需要满足叉积 $> 0$。

## AC code

```cpp
#include<bits/stdc++.h>
using namespace std;
struct node{
    long long x,y;
};
node p[400005],q[400005];
int half(node p){
    return (p.y>0||(p.y==0&&p.x>0))?0:1;
}
long long cross(node a,node b){
    return a.x*b.y-a.y*b.x;
}
bool cmp(node a,node b){
    int ha=half(a),hb=half(b);
    if(ha!=hb){
        return ha<hb;
    }
    return cross(a,b)>0;
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    int T;
    cin>>T;
    while(T--){
        int n;
        cin>>n;
        for(int i=1;i<=n;i++){
            cin>>p[i].x>>p[i].y;
        }
        sort(p+1,p+n+1,cmp);
        for(int i=1;i<=n;i++){
            q[i]=p[i];
            q[i+n]=p[i];
        }
        int ans=0,j=1;
        for(int i=1;i<=n;i++){
            if(j<i+1){
                j=i+1;
            }
            while(j<i+n&&cross(p[i],q[j])>0){
                j++;
            }
            ans=max(ans,j-i);
        }
        cout<<ans<<"\n";
    }
    return 0;
}
```

---

### 题解 8：ABC481E 题解

- 作者：living_room_13（UID 1485773）
- 发布时间：2026-10-25 23:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/11ke67tg

# AT_abc481_e [ABC481E] Most Brilliant Starry Sky 题解

我们考虑到一条直线分割的两个部分肯定是在上部和在下部。对于一个斜率 $k$，一个点 $(x,y)$ 在下部的条件是 $kx>y$，分类讨论：

- 对于 $x>0$，$k>\frac{y}{x}$。
- 对于 $x<0$，$k<\frac{y}{x}$。

发现这个条件是可以二分的，所以我们对每个点的 $\frac{y}{x}$ 排序，注意统一分母的正负，做二分求出在下方的点，再从全部点中刨去在下方的点求出在上方的点就好了。

然后考虑 $k$ 怎么来。我们可以将一个经过某个点的直线旋转，使得这个点被分配到上方或者下方。但是如果有多个点使得经过这些点的直线斜率相等，那么 $x>0$ 的部分和 $x<0$ 的部分必然是一部分分配到上方，一部分分配到下方。所以我们可以记对于某个斜率记经过的 $x>0$ 的点的数量和经过的 $x<0$ 的点的数量，然后分配一下使得在上方的点最多以及在下方的点最多，注意这两个条件不一定要同时满足，可以构造两种方案。

特殊的，对于 $x=0$，在下方的条件就是 $y<0$。

复杂度 $O(n\log{n})$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
struct frc{
    int a,b;
    friend bool operator < (frc x,frc y){
        return x.a*y.b<x.b*y.a;
    }
};
int T;
int n;
int cnt0,cnt1;//在s方,在x方
int x[200005],y[200005];
frc k[200005];//斜率
vector<frc>vc[2];//按照0：x>0 1:x<0分段
//如果x=0,则直接拿y和0做比较
map<frc,int>p[2];
int gcd(int a,int b){
    if(!b){
        return a;
    }
    return gcd(b,a%b);
}
signed main(){
    cin>>T;
    while(T--){
        vc[0].clear();
        vc[1].clear();
        cnt0=0;
        cnt1=0;
        cin>>n;
        p[0].clear();
        p[1].clear();
        //up ok
        for(int i=1;i<=n;i++){
            cin>>x[i]>>y[i];
            int g=gcd(x[i],y[i]);
            if(x[i]/g<0){//统一正负
                k[i]={-y[i]/g,-x[i]/g};
            }else{
                k[i]={y[i]/g,x[i]/g};
            }
            if(x[i]>0){
                p[0][k[i]]++;//斜率相等且>0的
                vc[0].push_back(k[i]);
            }else if(x[i]<0){
                p[1][k[i]]++;//同上但<0
                vc[1].push_back(k[i]);
            }else{
                if(y[i]>0){
                    cnt0++;
                }else{
                    cnt1++;
                }
            }
        }
        sort(vc[0].begin(),vc[0].end());
        sort(vc[1].begin(),vc[1].end());
        int out=0;
        for(int i=1;i<=n;i++){
            if(x[i]==0){
                continue;
            }
            int add1=p[0][k[i]],add2=p[1][k[i]];
            int l=0,r=vc[0].size()-1,mid,ans=-1;//找>0中最后一个<k的
            while(l<=r){
                mid=(l+r)/2;
                if(vc[0][mid]<k[i]){
                    ans=mid;
                    l=mid+1;
                }else{
                    r=mid-1;
                }
            }
            l=0,r=vc[1].size()-1;//与上面相反
            int ans2=vc[1].size();
            while(l<=r){
                mid=(l+r)/2;
                if(k[i]<vc[1][mid]){
                    ans2=mid;
                    r=mid-1;
                }else{
                    l=mid+1;
                }
            }
            out=max(1ull*out,max(cnt1+ans+1+vc[1].size()-ans2+max(add1,add2),n-(cnt1+ans+1+vc[1].size()-ans2+min(add1,add2))));//cnt1始终在下
        }
        cout<<out<<"\n";
    }
}
```

---

### 题解 9：ABC481E

- 作者：Sean_Sein（UID 1528634）
- 发布时间：2026-10-25 22:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tog37aso

又是神秘的数学题。

## 题意

若无特殊说明，本文所指的极角均以 $x$ 轴非负半轴度数为 $0$，逆时针为正角方向。


给定若干个点，求一个角 $\theta$，使最多点的极角落在 $[\theta, \theta + \pi]$ 上，并求出最大的点数。保证任意两个点不与原点共线。

## 思路

首先按照极角排序。具体方式如下：

- 两点若在 $x$ 轴的异侧，则显然在 $x$ 轴上方的极角更小。
- 若在同侧，则用叉积比较极角大小。具体地，若有两个向量 $\mathbf{a} = (x_1, y_1), \mathbf{b} = (x_2, y_2)$，则当且仅当两向量的叉积 $\mathbf{a}\times \mathbf{b} = x_1y_2 - x_2y_1 > 0$ 时，$\mathbf{a}$ 的极角更小，证明略。
- 特殊地，两点若有一点在 $x$ 轴上，则其极角可能为 $0$（在正半轴）或 $\pi$（在负半轴），视情况讨论另一点即可。

由于是按照类似于环形进行排列的，所以需要考虑破环成链。

接着我们发现符合要求的一组点一定在排序好（且破环成链后）的一段连续区间上，且左端点向右时右端点一定不向左，因此可以使用双指针法。

具体地，我们有左右端点变量 $i,j$，枚举每个 $i$ 时：

- 令 $j \gets \max(j, i + 1)$。
- 贪心地向右移动 $j$，找到第一个点 $j$，使 $\angle P_iOP_j > \pi$，并更新答案 $ans\gets \max(ans, j - i)$，此处仍可用叉积判断。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define pii pair<int, int>
#define x first
#define y second
using namespace std;

const int N = 2e5 + 20;
pii A[N];

int cross(pii a, pii b) {return a.x * b.y - a.y * b.x;}
bool check(pii a) {return a.y > 0 || (a.y == 0 && a.x > 0);}
bool cmp(pii a, pii b){
    if(check(a) != check(b)) return check(a) < check(b);
    return cross(a, b) > 0;
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T; cin >> T;
    while(T--){
        int n; cin >> n;
        for(int i = 1; i <= n; ++i) cin >> A[i].x >> A[i].y;
        sort(A + 1, A + n + 1, cmp);

        int ans = 0, j = 0;
        for(int i = 1; i <= n; ++i){
            j = max(j, i + 1);
            while(j < i + n && cross(A[i], A[(j - 1) % n + 1]) > 0) ++j; // 更加优雅（并非）的破环成链，无需复制，只用对 j 取模，使索引直接回到数组开头部
            ans = max(ans, j - i);
        }
        cout << ans << endl;
    }
    return 0;
}
```

---

### 题解 10：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：miller2014（UID 1490150）
- 发布时间：2026-10-25 14:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m9xbtiw9

以原点为中心按顺时针扫描时后被扫描的更大。

对于所有点，我们按升序排序。

排好后将整个数组复制一份。对于第 $l$ 个点 $(x_l,y_l)$，找出第一个比 $(-x_l,-y_l)$ 大的点。设其在数祖下标中为 $r_l$，答案就是 $\max\limits_{i=1}^{n}\{r_l-l,n-r_l+l\}$。注意，由于点的大小关系成环状，所以我们要判断：

- $r_l<l$ 时，$r_l$ 变为 $r_l+n$；
- $r_l-n>l$ 时，$r_l$ 变为 $r_l-n$。

::::info[代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=4e5+5;
int t,n,ans;
struct point
{
    int x,y;
    bool operator<(const point &a) const{return (((a.y>0||(a.y==0&&a.x>0))?0:1)!=((y>0||(y==0&&x>0))?0:1))?(((a.y>0||(a.y==0&&a.x>0))?0:1)>((y>0||(y==0&&x>0))?0:1)):(x*a.y-y*a.x?x*a.y-y*a.x<0:x*x+y*y<a.x*a.x+a.y*a.y);}
    bool operator>(const point &a) const{return (((a.y>0||(a.y==0&&a.x>0))?0:1)!=((y>0||(y==0&&x>0))?0:1))?(((a.y>0||(a.y==0&&a.x>0))?0:1)<((y>0||(y==0&&x>0))?0:1)):(x*a.y-y*a.x?x*a.y-y*a.x>0:x*x+y*y>a.x*a.x+a.y*a.y);}
    bool operator==(const point &a) const{return (((a.y>0||(a.y==0&&a.x>0))?0:1)!=((y>0||(y==0&&x>0))?0:1))?0:(x*a.y-y*a.x?0:x*x+y*y==a.x*a.x+a.y*a.y);}
}a[N];
signed main()
{
    cin>>t;
    while(t--)
    {
        cin>>n;
        for(int i=1;i<=n;i++)cin>>a[i].x>>a[i].y;
        sort(a+1,a+1+n);
        for(int i=1;i<=n;i++)a[n+i]=a[i];
        for(int l=1;l<=n;l++)
        {
            int r=upper_bound(a+1,a+1+n+n,point{-a[l].x,-a[l].y})-a;
            if(r-n>l)r-=n;
            if(r<l)r+=n;
            ans=max(ans,max(r-l,n-(r-l)));
        }
        cout<<ans<<"\n";
        ans=0;
    }
    return 0;
}
```

---

### 题解 11：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：dvsfanjo（UID 1198462）
- 发布时间：2026-10-25 13:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/a086jtpw

## solution

给定平面上 $n$ 个点，找一条经过原点的直线把平面分为两个部分，求其中一个部分点数的最大值。

假想把所有点映射至单位圆上，此时对于定的经过原点的直线，点相对于直线的上下关系并不会改变，所以说，只要在这个单位圆的圆周上找到一个半圆（不算端点），则存在一条经过原点直线把这个半圆上的点和不在半圆上的点分开。

题解想法就出来了，一条直线一定会分为两个半圆，而答案就是这两个半圆中点数的最大值，先把所有点按照极角排序，然后双指针维护一个严格不算端点的半圆，每次维护半圆上的点数和不在半圆上的点数即可。

## code

```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define int long long
#define double long double
using namespace std;
const int maxn = 2e5 + 5;
int n;
struct node {
	int x, y;
} a[maxn << 1];  
inline int half(node p) {
	return !(p.y > 0 || (p.y == 0 & p.x > 0));
}
inline __int128 cross(node a, node b) {
	return (__int128)a.x * b.y - (__int128)a.y * b.x;
}
inline __int128 dot(node a, node b) {
	return (__int128)a.x * b.x + (__int128)a.y * b.y;
}
bool operator < (node a, node b) {
	int ha = half(a), hb = half(b);
	if (ha ^ hb) return ha < hb;
	if (cross(a, b) != 0) return cross(a, b) > 0;
	return dot(a, a) < dot(b, b);
}
bool check(node a, node b) {
	if (cross(a, b)) return cross(a, b) > 0;
	return dot(a, b) > 0;
}
void solve() {
	cin >> n;
	for (int i = 1; i <= n; i++) cin >> a[i].x >> a[i].y;
	sort(a + 1, a + n + 1);
	for (int i = 1; i <= n; i++) a[i + n] = a[i];
	int ans = 0;
	for (int i = 1, j = 1; i <= n; i++) {
		j = max(j, i); 
		while (j < i + n - 1 && check(a[i], a[j + 1])) j++;
		ans = max({ans, j - i + 1, n - (j - i + 1)});
	}
	cout << ans << '\n';
	return;
}
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0); 
	int T; cin >> T; while (T--) solve();
	return 0;
}
```

---

### 题解 12：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：signed_long_long（UID 741314）
- 发布时间：2026-10-25 10:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b2obyxys

可以将点按照 与原点连线 与纵轴正方向 顺时针夹角排序，于是可以发现被直线分在一起的点永远是连续的，可以通过双指针来找到答案。

:::info[如何算那个夹角？]
因为 $x$ 和 $y$ 很大，使用三角函数算夹角可能会有精度问题，那我们最好不要算夹角。

那怎么排序呢？在比较函数（`bool cmp(node a,node b)`）中，一般情况下，我们可以把点 $a$ 和 $b$ 向原点连一条直线，接着计算它们的斜率，按照 $k_a>k_b$ 排序。但是只是这样有问题，比如当 $x_a$ 和 $x_b$ 的正负性不同时：

![](https://cdn.luogu.com.cn/upload/image_hosting/ro6987jo.webp)

那么对于这种情况我们要特判，在它们的正负性不同时，直接让 $a$ 排在 $b$ 前面。

接着是 $x_a=0$ 或 $x_b=0$ 时，此时计算斜率会除以 $0$，所以也应特判：

- $x_a=0$ 且 $y_a>0$ 时：夹角为 $0\degree$，点 $a$ 肯定应该排在最前面。
- $x_a=0$ 且 $y_a\le 0$ 时：此时如果 $x_b\ge0$ 那么 $b$ 应该在前，$x_b<0$ 那么 $b$ 应该在后。（其实 $x_b=0$ 时又应该分类讨论，但是两种情况中 $b$ 在前都没有不合法，所以直接 $b$ 在前了）

$x_b=0$ 的情况同理。

$k$ 的计算也有可能爆精度，所以用了叉乘。

```cpp
bool cmp(node a,node b){
    if(a.x==0||b.x==0){
        if(a.x==0){
            if(a.y>0) return 1;
            return b.x<0;
        }
        if(b.y>0) return 0;
        return a.x>0;
    }
    if(a.x/llabs(a.x)!=b.x/llabs(b.x)) return a.x>b.x;
    return a.y*b.x>a.x*b.y;
}
//用叉乘绝对不是因为之前的一次ABC卡double的精度赛后1min过F弄出心理阴影了（
```
:::

:::info[双指针如何判断夹角 $<180\degree$]
首先 $x_a=0$ 或 $x_b=0$ 的情况要特判，稍微推一下即可。

有两种情况，分别是 $x_a>0$ 的和 $x_a<0$ 的。但是结论一样。

### $x_a>0$ 时

如果 $x_a>0$，那么 $b$ 应该在直线 $AO$ 的下方，计算一下 $AO$ 的 $k$ 即可。（$b$ 显然等于 $0$）

之后我们就会得到 $y_b\le ky_a$，把 $k$ 换掉即 $y_b\le \dfrac{y_ax_b}{x_a}$。

因为 $x_a>0$，所以直接把 $x_a$ 乘到左边，即 $y_bx_a\le y_ax_b$。

### $x_a<0$ 时

此时 $b$ 应该在上方，即 $y_b\ge \dfrac{y_ax_b}{x_a}$，但是因为 $x_a<0$，乘过去要变号，所以就是 $y_bx_a\le y_ax_b$。

但这是如果 $A,O,B$ 共线会导致直线与点重合，不符合题意，应该特判 $A,B$ 分别在 $O$ 的两端时，把 $\le$ 或 $\ge$ 改成 $<$ 或 $>$！

```cpp
bool c180(node a,node b){
    if(a.x==0&&a.y>0) return b.x>0;
    if(a.x==0&&a.y<0) return b.x<0;
    if(b.x==0&&b.y>0) return a.x<0;
    if(b.x==0&&b.y<0) return a.x>0;
    if(a.x/llabs(a.x)==b.x/llabs(b.x)) return a.y*b.x>=a.x*b.y;
    return a.y*b.x>a.x*b.y;
}
//呃呃不就不等式吗
//我怎么错了这么多次
```
:::

:::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
//顺便求助怎么改掉dill的习惯，感觉UB容易挂
int n;
const int N=5e5+10;
struct node{int x,y;}g[N];
bool cmp(node a,node b){
    if(a.x==0||b.x==0){
        if(a.x==0){
            if(a.y>0) return 1;
            return b.x<0;
        }
        if(b.y>0) return 0;
        return a.x>0;
    }
    if(a.x/llabs(a.x)!=b.x/llabs(b.x)) return a.x>b.x;
    return a.y*b.x>a.x*b.y;
}
bool c180(node a,node b){
    if(a.x==0&&a.y>0) return b.x>0;
    if(a.x==0&&a.y<0) return b.x<0;
    if(b.x==0&&b.y>0) return a.x<0;
    if(b.x==0&&b.y<0) return a.x>0;
    if(a.x/llabs(a.x)==b.x/llabs(b.x)) return a.y*b.x>=a.x*b.y;
    return a.y*b.x>a.x*b.y;
}
void work(){
    cin>>n;
    for(int i=1;i<=n;i++) cin>>g[i].x>>g[i].y;
    sort(g+1,g+n+1,cmp);
    for(int i=1;i<=n;i++) g[i+n]=g[i];
    int ans=0;
    for(int l=1,r=1;l<=n;l++){
        r=max(r,l+1);
        while(r<2*n&&c180(g[l],g[r])) r++;
        r=min(r,n+l);
        ans=max(ans,r-l);
    }
    cout<<n<<"\n";
}
signed main(){
    int T;
    cin>>T;
    while(T--) work();
    return 0;
}
```
:::

总结：Atcoder 怎么又出数学题……

---

### 题解 13：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：Zz20140214（UID 1691507）
- 发布时间：2026-10-27 13:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/a1krex5e

先将每个点的极角，即向原点连线后与 x 轴正半轴的夹角从小到大排序后，选取最长的连续部分使得此段的最大极角差值小于等于 180 度。

注意：在处理极角时不要使用浮点数，容易出现精度问题，可使用叉积。对于向量 $\vec{a}=(x_1,y_1)
$ 和向量 $\vec{b}=(x_2,y_2)
$，叉积为 $x_1 \times y_1 - x_2 \times y_1$。若二者不在同一平面，将上半面的排在前面，否则比较二者的叉积。若叉积大于零，则说明 $\vec{b}$ 在 $\vec{a}$ 的逆时针，即 $\vec{a}$ 的极角更小，将 $\vec{a}$ 排在前面；否则将 $\vec{b}$ 排在前面。

排序完成后，相当于对环找最长的使得极角差值小于等于 180 度的连续部分。一种做法是破环为链，将数组复制一遍再操作即可。

注意：判断正半面的条件不止可以纵坐标大于 0，还可能在 x 轴正半轴。

```c++
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 2e5 + 10;
pair<int, int> a[2 * N];
bool f(pair<int, int> x) { // 检测在哪一半面 
	return x.second > 0 || (x.second == 0 && x.first > 0);
}
bool cmp(pair<int, int> x, pair<int, int> y) {
	if (f(x) != f(y)) return f(x);
	return x.first * y.second - y.first * x.second > 0; // 计算叉积
}
bool check(pair<int, int> x, pair<int, int> y) { // 检测夹角是否小于180度
	return x.first * y.second - x.second * y.first > 0; // 检查叉积 
}
signed main() {
	int t;
	cin >> t;
	while (t--) {
		int n;
		cin >> n;
		for (int i = 1; i <= n; i++) cin >> a[i].first >> a[i].second;
		sort(a + 1, a + n + 1, cmp);
		for (int i = n + 1; i <= 2 * n; i++) a[i] = a[i - n];
		int ans = 0, r = 0;
		for (int l = 1; l <= n; l++) {
			if (r < l) r = l;
			while (r + 1 < l + n && check(a[l], a[r + 1])) r++;
			ans = max(ans, r - l + 1);
		}
		cout << ans << '\n';
	}
	return 0;
}

```

---

### 题解 14：ABC481E 题解

- 作者：_Weslie_（UID 511959）
- 发布时间：2026-10-26 20:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kb31g6vm

![](https://cdn.luogu.com.cn/upload/image_hosting/jxhbb489.webp)

请输入文本。

我们很显然把点按照 $\dfrac{y}{x}$ 排序，然后去枚举斜率。但是这样做会有非常多的细节，比如：你在哪个象限？你的斜率能不能取到？$x=0$ 怎么办？非常恶心人。

我们不妨换一种思考方式：我们按照直线的倾斜角排序。STL 中的 `atan2l` 函数就是用来计算这个的。

它的调用方式是：`atan2l(y,x)`，返回的是弧度制意义下的 $\arctan \dfrac{y}{x}$（返回的是 $[-\pi,\pi]$ 区间范围内的值），如果 $x=0$ 则根据 $y$ 的正负返回 $-\dfrac{\pi}{2}$ 或 $\dfrac{\pi}{2}$。

下面给出了几个例子：

我们使用以下代码：

```
#include<bits/stdc++.h>
using namespace std;
int main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cout<<atan2l(0,-1)<<'\n'<<atan2l(0,1)<<'\n'<<atan2l(-1,0)<<'\n'<<atan2l(1,0)<<'\n';
	return 0;
}
```

得到

| $x$  |  $y$ | $\operatorname{atan2l}(x,y)$  |
|:-:|:-:|:-:|
|  $-1$ | $0$  |  $3.14159$（即 $\pi$） |
| $1$  |  $0$ | $0$  |
| $0$  | $1$  | $1.5708$（即 $\dfrac{\pi}{2}$）  |
| $0$  | $-1$  | $-1.5708$（即 $-\dfrac{\pi}{2}$）  |

我们注意到该函数返回的结果有负数，不易于计算，因此对于 $<0$ 的部分我们把角度加 $2\pi$ 转为正数。

然后我们考虑断环为链，把 $n$ 个点拆成 $2n$ 个点，每次维护一个倾斜角差 $< \pi$ 的极大区间（我们复制 $k\pi$ 的第二份的时候，倾斜角要改为 $(k+2)\pi$，也就是又旋转了 $2\pi$）。这个使用双指针是容易的。

要求 $<\pi$ 的原因是我们要求线上不能有任何的点，所以线就得在点的基础上稍微偏移一点，从而导致不能取等。

然后你愉悦的使用了小数来判断倾斜角是否 $< \pi$，然后你就会发现雷霆：

![](https://cdn.luogu.com.cn/upload/image_hosting/ldf17nkb.webp)

为什么呢？因为你被卡精度了。

虽然 `atan2l` 返回的是 `long double` 类型，但是我们还是被卡掉了，原因是涉及到了浮点数比较（$< \pi$）。

那我们还有没有任何判断这个东西的方法呢？

我们考虑向量法。设 $\vec{a}=(x_1,y_1)$ 和 $\vec{b}=(x_2,y_2)$ 两个向量，我们记

$$\vec{a}\times\vec{b}=x_1y_2-x_2y_1$$

那么有：

如果 $\vec{a}\times\vec{b}>0$，那么说明对 $\vec{a}$，将其逆时针旋转 $\theta(\theta \in [0,\pi)$，可以使得 $\vec{a}$ 与 $\vec{b}$ 共线。也就是说，我们枚举 $l,r$，如果 $\vec{a_l}\times\vec{a_r}<0$，那么 $\vec{a_l},\vec{a_r}$ 之间夹角 $<\pi$。

那么这样就只有整数运算，就不会被卡精度了。

::::success[Code]
```
#include<bits/stdc++.h>
using namespace std;
const int N=400005;
const long double eps=1e-7,pi=3.1415926535897932384;
struct node{
	long double x,y,k;
	friend bool operator <(node _,node __){
		return _.k<__.k;
	}
}a[N];
int n;
double x,y;
bool check(int l,int r){
	return l==r || a[l].x*a[r].y-a[r].x*a[l].y>0;
}
void solve(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i].x>>a[i].y;
		a[i].k=atan2l(a[i].y,a[i].x);
		if(a[i].k<0)a[i].k+=2*pi;
		a[i+n]=a[i];
		a[i+n].k=a[i].k+2*pi;
	}
	int ans=0;
	sort(a+1,a+n*2+1);
	for(int l=1,r=1;l<=n;l++){
		while(r<n+l&&check(l,r)){
			r++;
		}
		ans=max(ans,r-l);
	}
	cout<<ans<<'\n';
}
int main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	int T;cin>>T;
	while(T--)solve();
	return 0;
}

```


::::

---

### 题解 15：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-10-26 11:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/plpkhwbb

# 题意
给定一堆点（非原点），作一条经过原点且不经过任一给定点的直线，将平面划分为两部分，求其中一部分的最大点数。

# 做法
`cmath` 头文件中有一个函数 `atan2(y,x)`，它返回经过原点和点 $(x,y)$ 的射线与横轴的夹角，范围为 $(-\pi,\pi]$。

![](https://cdn.luogu.com.cn/upload/image_hosting/dzyoxent.webp)

因此用 `atan2` 计算所有点的夹角并升序排序。先钦定直线穿过某个点，则一条过原点直线相当于用某个角 $\theta$ 和角 $\theta+\pi$ 将序列分为两段（即下图绿色、蓝色区域）。可用二分求出两段的长度。显然会选较长的段。

但直线不能穿过点，因此 $\theta$ 和 $\theta+\pi$（即下图两块红色区域）中恰有一个角度进入所选段，显然选点数较多的角度进入。因此最终结果为蓝色区域与绿色区域的较大值，加上两块红色区域的较大值。

![](https://cdn.luogu.com.cn/upload/image_hosting/1tp8gl0i.webp)

最后取个最大值即可。细节详见代码。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define ld long double // 用 long double 减小精度误差
#define pr pair<int,int>
#define fi first
#define se second
#define endl '\n'
using namespace std;
const int N=500005;
const ld pi=3.141592653589793238462643383279502884197169399375105820974944l;
int t,n,x[N],y[N];
ld d[N];
inline int getcnt(long double dd){ // 计算某种角度的出现次数
	return upper_bound(d+1,d+n+1,dd)-lower_bound(d+1,d+n+1,dd);
}
inline void solve(){
	cin>>n;
	for(int i=1;i<=n;i++)cin>>x[i]>>y[i],d[i]=atan2((ld)y[i],(ld)x[i]); // 计算角度
	sort(d+1,d+n+1); // 按角度排序
	int res=0;
	for(int i=1;i<=n;){ // 枚举直线一端角度
		long double w=d[i]; 
		int ni=upper_bound(d+1,d+n+1,w)-d; // 下一个不同角度的点
		long double nw=w;
		if(nw>0){
			nw-=pi; // 求另一端角度
			int cnt=(lower_bound(d+1,d+n+1,w)-upper_bound(d+1,d+n+1,nw)); // 两端中间的个数（即蓝色区域）
			res=max(res,max(getcnt(w),getcnt(nw))+max(cnt,n-getcnt(w)-getcnt(nw)-cnt)); // 蓝色区域与绿色区域的较大值，加上两块红色区域的较大值
		}
		else{ // 同理
			nw+=pi;
			int cnt=(lower_bound(d+1,d+n+1,nw)-upper_bound(d+1,d+n+1,w));
			res=max(res,max(getcnt(w),getcnt(nw))+max(cnt,n-getcnt(w)-getcnt(nw)-cnt));
		}
		i=ni; // 跳到下一个不同颜色
	}
	cout<<res<<'\n';
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>t;
	while(t--)solve();
	return 0;
}
```
:::

---

### 题解 16：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：xzys（UID 1062508）
- 发布时间：2026-10-25 17:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ztpwft1o

# 题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

## 思路

我们需要画一条经过原点的直线，并选择直线一侧的区域，使这个区域包含尽可能多的星星。由于没有任何星星位于原点，也没有两颗星星与原点共线，因此每颗星星都可以用它相对于原点的方向来描述，而且任意两颗星星的方向都不相同。

一条经过原点的直线会把平面分成两个半平面。我们可以把其中一个半平面看成从某个方向开始，沿逆时针方向旋转 $180^\circ$ 所覆盖的区域。

于是问题就变成在所有星星的方向中，找到一个角度跨度小于 $180^\circ$ 的连续区间，使其中包含的星星数量最多。

接下来考虑如何将这个几何问题转化成容易处理的序列问题。

对于每颗星星，我们可以按照它相对于原点的极角从小到大排序。为了避免使用反三角函数计算角度，我们直接利用向量的叉积进行比较。设两个星星对应的向量分别为 $(x_1,y_1)$ 和 $(x_2,y_2)$，它们的叉积为 $x_1y_2-y_1x_2$。

当两个向量的夹角在 $0^\circ$ 到 $180^\circ$ 之间时，叉积为正；当夹角为 $180^\circ$ 时，叉积为零；当夹角在 $180^\circ$ 到 $360^\circ$ 之间时，叉积为负。

不过，仅仅比较叉积还不能直接完成排序，因为叉积的正负还受到向量所在半平面的影响。

因此，我们先将所有向量按照所在半平面分成两类：
- 第一类是 $y>0$，或者 $y=0$ 且 $x>0$ 的向量，即极角位于 $[0^\circ,180^\circ)$；
- 第二类是剩余的向量，即极角位于 $[180^\circ,360^\circ)$。

我们先按照类别排序，同一类别内再根据叉积的正负关系确定先后顺序，就可以得到完整的逆时针极角序列。

完成排序后，问题就变成了在这个循环序列中寻找最长的连续区间，使区间内任意星星与区间起点对应的向量之间的逆时针夹角都小于 $180^\circ$。

由于极角是循环的，如果区间跨过了 $360^\circ$ 与 $0^\circ$ 的分界处，直接在原数组上进行处理就不方便了。我们可以将排序后的序列复制一遍，接在原序列末尾。这样，原本跨越圆周边界的连续区间，也会变成新序列中的普通连续区间。

接下来使用双指针维护满足条件的区间。令左指针 $i$ 表示当前区间的起点，右指针 $j$ 表示区间的右边界。由于区间中的星星必须位于从起点向量逆时针旋转不足 $180^\circ$ 的范围内，因此只需要不断检查起点向量与右端向量的叉积。当叉积大于零时，说明两者的逆时针夹角小于 $180^\circ$，右指针就可以继续向右移动；一旦叉积不再大于零，就说明已经到达当前允许的角度范围之外，不能再将该星星加入区间。

这里要使用严格大于零的判断。因为题目规定直线不能经过任何星星，而叉积等于零意味着两个向量共线。由于不存在两颗不同星星与原点共线的情况，这种情况只可能出现在同一个向量与自身比较时，或者复制数组后再次遇到同一颗星星时。后者对应角度跨度达到 $360^\circ$，显然不应该被纳入当前的半平面。

每确定一个左端点，就用当前右指针与左指针的距离更新答案。由于数组已经复制了一遍，右指针最多只能移动到左端点之后的 $n-1$ 颗星星范围内，代码通过限制 $j<i+n$ 保证不会把同一颗星星重复计算。随着左指针不断向右移动，右指针不需要回退，因为极角有序，满足条件的右边界也只会向前移动。

最终，所有可能的起点都被考虑过，记录到的最大区间长度就是能够被某个半平面包含的最多星星数量，也就是题目要求的答案。

## 代码

<https://atcoder.jp/contests/abc481/submissions/80330468>。

::::success[代码]
```cpp
#include <bits/stdc++.h>
#define endl '\n'
using namespace std;

int T, n, ans;

struct STRUCT
{
    long long x, y;
} p[400005];

long long cal(STRUCT a, STRUCT b) { return a.x * b.y - a.y * b.x; }

bool cmp(STRUCT a, STRUCT b)
{
    int ha = (a.y > 0 || (a.y == 0 && a.x > 0)) ? 0 : 1;
    int hb = (b.y > 0 || (b.y == 0 && b.x > 0)) ? 0 : 1;
    if (ha != hb)
        return ha < hb;
    return cal(a, b) > 0;
}

void mian()
{
    ans = 1;
    cin >> n;
    for (int i = 1; i <= n; i++)
        cin >> p[i].x >> p[i].y;
    sort(p + 1, p + n + 1, cmp);
    for (int i = 1; i <= n; i++)
        p[i + n] = p[i];
    for (int i = 1, j = 1; i <= n; i++)
    {
        j = max(j, i + 1);
        while (j < i + n && cal(p[i], p[j]) > 0)
            j++;
        ans = max(ans, j - i);
    }
    cout << ans << endl;
}

int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> T;
    while (T--)
        mian();
    return 0;
}
```
::::

---

### 题解 17：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：zhoubingyan2012（UID 1799673）
- 发布时间：2026-10-25 11:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f0s2jlcg

前置芝士：[极坐标](https://baike.baidu.com/item/%E6%9E%81%E5%9D%90%E6%A0%87/7607962)。

把每个点的坐标表示成极坐标。不难发现每个点到原点的距离并不重要，因此可以直接把距离扔掉，只保留极角。

使用 `atan2` 函数计算每个点的极角，得到一个范围在 $(-\pi,\pi]$ 之间的角度。

我们设画出来的直线极角是 $\alpha$，由于 $\alpha$ 和 $\alpha+2\pi$ 是等价的，那么直线两侧的区域对应的极角就是 $(\alpha,\alpha+\pi)$ 和 $(\alpha+\pi,\alpha+2\pi)$ 两段开区间，这样就相当于在区间中查询一个长度为 $\pi$ 的开区间内最多能包含几个点。

把所有极角排序。为了处理跨越边界的情况，把所有角都加上 $2\pi$ 并复制一倍在末尾，这样就可以用滑动窗口来维护，双指针即可。

会有一点卡精度，需要开 `long double`。

```cpp
#include<bits/stdc++.h>
#define double long double
using namespace std;
int read(){
    int x=0,f=1;
    char ch=getchar();
    while(!isdigit(ch)){
        if(ch=='-') f=-1;
        ch=getchar();
    }
    while(isdigit(ch)) x=x*10+ch-'0',ch=getchar();
    return x*f;
}
const int N=400005;
const double PI=acos(-1.0l);
int n;
double a[N];
void solve(){
    n=read();
    for(int i=1;i<=n;i++){
        int x=read(),y=read();
        a[i]=atan2l((double)y,(double)x);
    }
    sort(a+1,a+n+1);
    for(int i=1;i<=n;i++) a[i+n]=a[i]+2*PI;
    int ans=0;
    for(int l=1,r=1;l<=n;l++){
        r=max(l,r);
        while(r+1<=l+n-1&&a[r+1]-a[l]<PI) r++;
        ans=max(ans,r-l+1);
    }
    printf("%d\n",ans);
}
int main(){
    int T=read();
    while(T--) solve();
    return 0;
}
```

---

### 题解 18：题解：AT_abc481_e [ABC481E] Most Brilliant Starry Sky

- 作者：lcliruiyan（UID 1337506）
- 发布时间：2026-10-25 08:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ed9nzzmt

[题目传送门](https://www.luogu.com.cn/problem/AT_abc481_e)

::::info[前置知识]
极角：平面内两点与一个定点的连线的夹角。本文中的极角均指平面直角坐标系内的两点与原点连线的夹角。
::::

本题可以分别枚举 $n$ 个点，计算这条直线无限接近于第 $i$ 个点时，这条直线分成的两个区域点的数量，并取最大值即可。

那么，怎么计算一条直线分成的区域中的点的数量呢？由于直线必须穿过原点，我们可以以原点为分界点，将一条直线看作两条重合的射线其中一条旋转 $180$ 度后组成的，这两条射线旋转时经过的点的数量就是其中一个区域的点的数量。

有左右两条射线，要维护射线中间所夹的点的数量，容易想到可以用双指针维护。可以将尺取法中左右端点的距离转化为两条射线的夹角，由于题目保证没有两点与原点共线，那么被两条射线所夹的点与原点连线后可以将射线所夹的范围恰好分完。一条射线只要被两条相邻的连线所夹，那么这条射线无论在这个区域中什么地方计算出的结果都一致。所以只考虑直线无限接近于某个点而不穿过该点，而当前区间包含该点，就完成了转化。由于射线转动的角度是任意的，所以需要破环成链。

接下来，我们只需要不断移动双指针，使当前的节点区间一直满足当前区间中最大的夹角不超过 $180$ 度并且当前区间已经最大即可。

那么，如何判断当前区间最大的夹角不超过 $180$ 度呢？可以先提前按夹角大小从小到大给点排序，然后区间中最大的夹角就是最右侧的点与最左侧的点的极角。接下来我将用三角函数来推导两点的坐标与极角的关系。

![](https://cdn.luogu.com.cn/upload/image_hosting/9vkn05dn.webp)

如图，根据三角函数的定义可以直接写出 $\cos \beta=\dfrac{x_2}{r_2},\cos \alpha=\dfrac{x_1}{r_1},\sin \beta=\dfrac{y_2}{r_2},\sin \alpha=\dfrac{y_1}{r_1}$，$\sin \angle AOB=\sin(\alpha - \beta)$。根据三角恒等式，$\sin(\alpha - \beta)=\sin \alpha \cdot \cos \beta - \cos \alpha \cdot \sin \beta=\dfrac{y_1}{r_1} \cdot \dfrac{x_2}{r_2} - \dfrac{x_1}{r_1} \cdot \dfrac{y_2}{r_2}=\dfrac{y_1 x_2 - x_1 y_2}{r_1 r_2}$。观察图像可知，$r_1$ 和 $r_2$ 为三角形的斜边，长度非负，所以 $\sin(\alpha - \beta)$ 的符号和 $y_1 x_2 - x_1 y_2$ 的符号相同。

接下来分类讨论。

1. 当 $0^\circ < \alpha - \beta < 180^\circ$ 时，$\sin(\alpha - \beta)$ 为正。

2. 当 $-180^\circ < \alpha - \beta < 0^\circ$ 时，$\sin(\alpha - \beta)$ 为负。

3. 当 $\alpha - \beta = 180^\circ$ 或 $\alpha - \beta = 0^\circ$ 时，$\sin(\alpha - \beta)=0$。

综上，根据 $y_1 x_2 - x_1 y_2$ 的正负情况，我们就能判断出 $\alpha$ 和 $\beta$ 的大小关系。

## code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int t,n;
struct stars{
	int x,y;
}p[400005];
int cross(stars a,stars b){
	return a.x*b.y-b.x*a.y;
}
bool cmp(stars a,stars b){
    bool ua=a.y>0||(a.y==0&&a.x>0);//a是否在上半平面 
    bool ub=b.y>0||(b.y==0&&b.x>0);//b是否在上半平面 
    if(ua!=ub)return ua;//不在同一半平面，返回上半平面的点 
    return cross(a,b)>0;//如果cmp(a,b)>0，则a的极角更小，排在前面 
}
signed main(){
    cin>>t;
    while(t--){
        cin>>n;
        for(int i=1;i<=n;i++)
			cin>>p[i].x>>p[i].y;
        sort(p+1,p+n+1,cmp);
        for(int i=1;i<=n;i++)//破环成链 
			p[i+n]=p[i];
        int ans=0,r=1;
        for(int i=1;i<=n;i++){//尺取法 
            r=max(r,i+1);
            while(r<i+n&&cross(p[i],p[r])>0)r++;
            ans=max(ans,r-i);
        }
        cout<<ans<<'\n';
    }
    return 0;
}
```

---

