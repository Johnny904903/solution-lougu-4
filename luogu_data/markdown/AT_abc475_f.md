# AT_abc475_f [ABC475F] Rectangle Filling

- 难度：提高+/省选−（difficulty=4）
- 标签：枚举, 容斥原理, 双指针 two-pointer
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc475_f

## 题目描述

有一个 $H$ 行 $W$ 列的网格。将从上往下第 $i$ 行、从左往右第 $j$ 列的格子记为 $(i, j)$。

网格中的每个格子要么是白色，要么是黑色：如果 $S_i$ 的第 $j$ 个字符是 `.`，则 $(i, j)$ 是白色，如果是 `#`，则 $(i, j)$ 是黑色。

你最多可以进行如下操作一次：

- 选择一个矩形区域，并将该区域内的所有格子涂黑。更具体地说，选择整数 $h_1, h_2, w_1, w_2$，满足 $1 \leq h_1 \leq h_2 \leq H$ 且 $1 \leq w_1 \leq w_2 \leq W$，对于所有满足 $h_1 \leq h \leq h_2$、$w_1 \leq w \leq w_2$ 的 $(h, w)$，将其涂为黑色。

求通过最多进行一次上述操作，最终网格可能出现的不同状态数。这里，如果存在一对整数 $(i, j)$，$1 \leq i \leq H,\ 1 \leq j \leq W$，使得一个状态中 $(i, j)$ 是白色而另一个状态中 $(i, j)$ 是黑色，则认为这两个状态不同。

## 输入格式

输入按照下述格式由标准输入给出：

> $H$ $W$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_H$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 3
#..
.##
```

### 样例输出 #1

```text
7
```

### 样例输入 #2

```text
4 1
#
#
#
#
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
5 5
..##.
..#.#
.##.#
....#
##.##
```

### 样例输出 #3

```text
96
```

## 提示

### 样例解释 1

通过至多一次操作，可以得到的所有状态如下，共 $7$ 种：

```
#.. ##. #.# ### #.. ##. ###
.## .## .## .## ### ### ###
```

### 约束条件

- $1 \leq H, W$
- $H \times W \leq 2 \times 10^5$
- $H$ 和 $W$ 是整数。
- $S_i$ 是长度为 $W$ 仅包含 `.` 和 `#` 的字符串。

由 ChatGPT 5 翻译

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：AT_abc475_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-09-13 11:07
- 点赞：35
- 原文链接：https://www.luogu.com.cn/article/6tfart88

注意到在[我的 E 题题解](https://www.luogu.com.cn/article/rtarc5w7)中提到过一个用时：

> ……E 我用了将近一个小时，而 F 只用了不到半小时。

但是你在排行榜上只能看到：

![](https://cdn.luogu.com.cn/upload/image_hosting/ey5mxgfc.webp)

这也没过 F 啊？

事实上是赛后 $5$min 过的，太菜了。

![](https://cdn.luogu.com.cn/upload/image_hosting/1fs8hxca.webp)

F 真没 E 难吧……

---

本篇题解较长，希望你能耐心看完喵！

首先注意到题目给的是 $nm \le 2 \times 10^5$，而不是经常给的 $n,m \le 1500$ 这类，这启示我们可以用 $O(n^2m)$ 或 $O(nm^2)$ 的方法搞过去。具体来说呢，我们令 $n \le m$（如果 $n > m$ 就翻转一下整个矩阵，并不会影响答案），那么就可以用 $O(n^2m)$ 的做法飞过去。

先不管别的，我们这里需要不重不漏地统计所有可能的最终数量，**不重不漏**，这很烦，我们如何判断一个方案不会被重复统计呢？答案是在最终的每个方案中，我们只在修改最小矩阵的方法那里累加这个方案的答案，其他结局一样但修改更大的做法，就不要带来贡献了。

说的没什么问题，但是新的问题出现了，如何判断当前选择的矩阵是否是最小的呢？注意到如果当前选择的矩阵不是最小的，那么其要么最顶上有一排黑色、要么最底下有一排黑色、要么最左边有一排黑色、要么最右边有一排黑色。即，类似以下这些的，都不行：

```
###  ...  #..  ..#
...  ...  #..  ..#
...  ###  #..  ..#
```

应该能看懂我想表达什么吧！那么有了这个判别方法，就可以继续思考做法了！

子矩阵一个个枚举是 $O(n^2m^2)$ 的，我们的时间预留只有 $O(n^2m)$，咋办？没事，双指针大力出马，我们先枚举 $p_1$ 和 $p_2$，表示当前考虑的矩阵的左上角行坐标为 $p_1$、右下角行坐标为 $p_2$。那么接下来要考虑的只有列了。

注意到这个东西具有单调性啊，可以双指针搞搞。具体来讲呢，我们枚举列的左端点 $i$，然后动态维护最小的右端点 $j$。什么情况下需要不断移动右端点呢？当然是因为最上面一排全黑的，或者最下面一排全黑的啦！因为这种情况不能被统计进答案，所以这个 $j$ 不合法，需要继续移动。具体判断上，我们可以开两个变量分别记录最上面一排和最下面一排**白的数量**，这样做的时候会更加方便一些，也只需要判断是否白的数量都至少为 $1$ 即可了。

唔，你这样确实处理了上下的黑白情况，但是左右的呢？左右的嘛，只有在最后累加答案的时候需要考虑。首先如果 $i$ 这一列在 $p_1$ 到 $p_2$ 这些行中全黑，那么 $i$ 不可能作为一个合法的左端点，虽然双指针照常跑，但是最后统计答案的时候直接放任不管；而我们当前求出了**最小的右端点 $j$**，那么所有 $j \le r \le m$ 的右端点都是可取到的，只要这一列不全黑就行。

判断列是否全黑可以依着列求一个前缀和；统计右端点数量时可以通过对非全黑列个数的后缀和维护一个数组来处理。然后统计答案的时候还得判断是否上下白都存在数量，因为即使找到了右端点，这个右端点也有可能是不合法的（我们不能准许右端点越界）。

具体实现上还有一些小细节，也可以参考一下我的代码喵。

::::success[code && [submission](https://atcoder.jp/contests/abc475/submissions/79228393)]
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
const int N = 2e5+5;
int n,m,sf[N];
LL Ans;
bool ff[N];
vector<int> vec[N],a[N],s[N];
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}

int main(){
    n=read(),m=read();
    for(int i=0;i<=n;i++)vec[i].resize(m+1);
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++){
            char ch;cin>>ch;
            if(ch=='#')vec[i][j]=1;
            else vec[i][j]=0;
        }
    if(n<=m){
        for(int i=0;i<=n;i++)a[i].resize(m+1);
        for(int i=1;i<=n;i++)
            for(int j=1;j<=m;j++)a[i][j]=vec[i][j];
    }
    else{
        for(int i=0;i<=m;i++)a[i].resize(n+1);
        for(int i=1;i<=n;i++)
            for(int j=1;j<=m;j++)a[j][i]=vec[i][j];
        swap(n,m);
    }
    //到这里 我们已经保证了 n<=m
    for(int i=0;i<=n;i++)s[i].resize(m+1);
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++)
            s[i][j]=s[i-1][j]+a[i][j];
            //做一个每一列的前缀和
    Ans=1;//可以不操作
    for(int p1=1;p1<=n;p1++)
        for(int p2=p1;p2<=n;p2++){
            //双指针做 所以要枚举上下夹层
            for(int i=1;i<=m;i++)
                if(s[p2][i]-s[p1-1][i]==p2-p1+1)ff[i]=1;//全 1
                else ff[i]=0;//有 0  可以接受
            for(int i=m;i>=1;i--)
                sf[i]=sf[i+1]+(!ff[i]);//后缀和 方便统计答案
            int now1=0,now2=0;//上下非 1 的数量
            for(int i=1,j=0;i<=m;i++){
                j=max(j,i-1);//前面的跳过了
                while(((!now1||!now2)&&j+1<=m)||(j<i)){
                    j++;
                    now1+=(a[p1][j]==0),now2+=(a[p2][j]==0);
                    if(now1&&now2)break;//都有值了你真牛逼
                    //否则还是得继续呆着
                }
                if(!ff[i]&&now1&&now2){
                    Ans+=sf[j];//累加上答案
                }
                now1-=(a[p1][i]==0),now2-=(a[p2][i]==0);
            }
        }
    cout<<Ans<<"\n";
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：ChthollyTree__（UID 788573）
- 发布时间：2026-09-15 21:24
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/dlwa1gb1

将题目转换成对于每种局面考虑其是否合法。

显然不用考虑本来就是黑色的格子，只需要考虑由白变黑的格子。

那么对于一个由白变黑的格子的集合 $S$，其符合条件当且仅当 $S$ 的最小外接矩形中最初是白色的点全部在 $S$ 中，于是每个最小外接矩阵都仅对应一个 $S$ 集合，且这些集合互不相同。

于是问题就变成了有多少个矩形可以成为一个白格子集合的最小外接矩阵。这一条件显然等价于这个矩阵的四条边上全都有白点。

于是考虑先通过反转矩阵使行数小于列数，令反转矩阵的行数为 $H$，列数为 $W$。

做法是枚举矩阵的上边、下边的行数（分别记为 $U$、$D$），再枚举每个列 $c$作为右边，如果 $(U,c)$ 到 $(D,c)$ 这一部分存在白点，那么设 $U$ 这一行在 $c$ 列之前的第一个白格列号为 $Uc$，$D$ 这一行在 $c$ 列之前的第一个白格列号为 $Dc$，则确定了上下右三条边的符合条件矩阵个数就是 $\min(Uc,Dc)$ 列以前满足 $(U,i)$ 到 $(D,i)$ 这一部分存在白点的列 $i$ 的个数，这

实现方法就是先固定 $U$ 从大到小枚举 $D$，实时更新每一列 $c$ 最近的一个白格的行号，然后就可以用最近白格的行号是否不小于 $U$ 来判断$(U,c)$ 到 $(D,c)$ 这一部分是否存在白点，然后用前缀和维护前缀中符合这一条件的点的个数即可。

然后由于保证了 $H<W$，因此时间复杂度为 $O(H^2W)\leq O(HW\sqrt{HW})$。

时间复杂度 $\mathcal O(H^2W)$

Code:
```cpp
#include <unordered_map>
#include <unordered_set>
#include <algorithm>
#include <iostream>
#include <utility>
#include <cstring>
#include <iomanip>
#include <vector>
#include <bitset>
#include <string>
#include <stack>
#include <queue>
#include <cmath>
#include <list>
#include <map>
#include <set>

#define c1(x) __builtin_popcount(x)
#define Code ios::sync_with_stdio(0);
#define by cin.tie(0);
#define ChthollyTree__ cout.tie(0);
#define uint unsigned long long
#define lowbit(x) x&-x
#define int long long
#define i128 __int128
#define pb push_back
#define ri register
#define il inline
#define db double

using namespace std;

typedef pair<int,int> pii;
typedef pair<db,db> pdd;

template<class T>
void read(T &a,bool f=0,char ch=getchar())
{
    for(a=0;ch<'0'||ch>'9';ch=getchar()) ch=='-' ?f=1:0;
    for(;ch>='0'&&ch<='9';ch=getchar()) a=(a<<3)+(a<<1)+(ch-'0');
    a=f?-a:a;
}

template<class T,class... Y>
void read(T &t,Y &... a)
{
    read(t);read(a...);
}

signed main()
{
    Code by ChthollyTree__
    int h,w;
    cin>>h>>w;
    vector<vector<char>> a(h+1,vector<char>(w+1));
    for(int i=1;i<=h;i++)
        for(int j=1;j<=w;j++)
            cin>>a[i][j];
    if(h>w)
    {
        vector<vector<char>> b(w+1,vector<char>(h+1));
        for(int i=1;i<=h;i++)
            for(int j=1;j<=w;j++)
                b[j][i]=a[i][j];
        swap(h,w);
        a=b;
    }
    vector<int> sum(w+10,0),last(w+1,0);
    int ans=1;
    for(int i=1;i<=h;i++)
    {
        for(int k=1;k<=w;k++) last[k]=0,sum[k]=0;
        for(int j=i;j<=h;j++)
        {
            int lasti=0,lastj=0;
            for(int k=1;k<=w;k++)
            {
                if(a[j][k]=='.') last[k]=j;
                sum[k]=sum[k-1]+(last[k]>=i);
                if(a[i][k]=='.') lasti=k;
                if(a[j][k]=='.') lastj=k;
                if(last[k]>=i)
                {
                    ans+=sum[min(lasti,lastj)];
                }
            }
        }
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 3：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：RainSea（UID 1542698）
- 发布时间：2026-09-13 15:10
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/xtibgslx

先思考怎么转化这个问题。

注意到每个最终状态由被涂黑的白色格子集合唯一决定，而这个集合的包围盒 $(r_1,r_2,c_1,c_2)$ 是唯一的。反过来，固定一个四元组，它对应的状态就是矩形 $[r_1,r_2] \times [c_1,c_2]$ 内的所有白色格子。

所以答案等于满足以下条件的四元组数量加一（不操作）：

 - 行 $r_1$ 在 $[c_1,c_2]$ 内有白格。
 - 行 $r_2$ 在 $[c_1,c_2]$ 内有白格。
 - 列 $c_1$ 在 $[r_1,r_2]$ 内有白格。
 - 列 $c_2$ 在 $[r_1,r_2]$ 内有白格。

考虑怎么计算。

首先若 $H>W$ 则交换行列，保证 $H \le W$。

枚举所有满足 $r_1 \le r_2$ 且两行都有白格的行对。

设 $C$ 为行 $[r_1,r_2]$ 内至少有一个白格的列集合，这里要保证升序。只要 $c_1,c_2 \in C$，列条件就自动成立。

对每个左端点 $l$（即 $c_1 = C_l$），用从右往左的预处理求出：

 - $\text{nxt1}_{l}$，表示 $C$ 中 $\ge l$ 且行 $r_1$ 在该列有白格的最小下标。
 - $\text{nxt2}_{l}$ 同理，行 $r_2$ 的最小下标。

则合法的右端点下标 $\ge \max(\text{nxt1}_l,\text{nxt2}_{l})$，贡献为 $k-\max(\text{nxt1}_l,\text{nxt2}_l)$。

最后统计即可。

时间复杂度应为 $\Omicron(HW\min(H,W))$。

:::info[代码]
```cpp
#include<bits/stdc++.h>
#define BuF 1<<20
#define IL inline
#define ll long long
#define ri register int
#define F(i,a,b) for(ri i=a;i<=b;i++)
#define FF(i,a,b) for(ri i=b;i>=a;i--)
#define u64 uint64_t
#define ull unsigned long long
#define i128 __int128
#define vec vector
#define vi vector<int>
#define vll vector<ll>
#define vb vector<bool>
#define prq priority_queue
#define pii pair<int,int>
#define pill pair<int,ll>
#define plli pair<ll,int>
#define um unordered_map
#define mii map<int,int>
#define us unordered_set
#define pb(x) push_back(x)
#define fi first
#define se second
#define fr() front()
#define bk() back()
#define beg() begin()
#define Fill(a,b) memset(a,b,sizeof(a))
#define Space putchar(' ')
#define Endl putchar('\n')
using namespace std;
const int N=500;
const ll inf=0x3f3f3f3f3f3f3f3fLL;
const double eps=1e-9;
char buf[BuF],*p1=buf,*p2=buf;
#define getchar_unlocked()((p1==p2)&&(p2=(p1=buf)+fread(buf,1,BuF,stdin),p1==p2)?EOF:*p1++)
int h,w,mn[N],mx[N];
ll ans=1;
vi r;
vec<string> s,ns;
IL int read(){
	int k=0,f=1;
	char c=getchar_unlocked();
	while(c<'0'||c>'9'){
		if(c=='-') f=-1;
		c=getchar_unlocked();
	}
	while(c>='0'&&c<='9') k=k*10+c-'0',c=getchar_unlocked();
	return k*f;
}
IL void write(ll x){
	if(x<0) putchar('-'),x=-x;
	if(x<10) putchar(x+'0');
	else write(x/10),putchar(x%10+'0');
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	cin>>h>>w;
    s.resize(h+1);
	F(i,0,h-1) cin>>s[i];
	if(h>w){
    	vec<string> ns(w,string(h,' '));
    	F(i,0,h-1){
        	F(j,0,w-1) ns[j][i]=s[i][j];
    	}
    	swap(h,w);
    	s=move(ns);
	}
    Fill(mn,-1),Fill(mx,-1);
    F(i,0,h-1){
        F(j,0,w-1){
            if(s[i][j]=='.'){
                if(mn[i]==-1) mn[i]=j;
                mx[i]=j;
            }
        }
    }
    F(i,0,h-1){
        if(mn[i]!=-1) r.pb(i);
    }
    vi pre((h+1)*w,0);
    F(i,1,h){
        F(j,0,w-1){
            pre[i*w+j]=pre[(i-1)*w+j]+(s[i-1][j]=='.');
        }
    }
    int sz=r.size();
    F(i,0,sz-1){
        int r1=r[i];
        F(j,i,sz-1){
            int r2=r[j];
			vi C;
			vb fl1(w,0),fl2(w,0);
			F(l,0,w-1){
    			if(s[r1][l]=='.') fl1[l]=1;
    			if(s[r2][l]=='.') fl2[l]=1;
			}
			F(l,0,w-1){
    			if(pre[(r2+1)*w+l]-pre[r1*w+l]>0) C.pb(l);
			}
			int k=C.size();
			vi nxt1(k+1,k),nxt2(k+1,k);
			int p1=k,p2=k;
			FF(l,0,k-1){
    			if(fl1[C[l]]) p1=l;
    			if(fl2[C[l]]) p2=l;
    			nxt1[l]=p1;
    			nxt2[l]=p2;
			}
			ll c=0;
			F(l,0,k-1){
    			int nd=max(nxt1[l],nxt2[l]);
    			if(nd<k) c+=k-nd;
			}
			ans+=c;
        }
    }
    write(ans);
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：Lovya（UID 555868）
- 发布时间：2026-09-13 22:24
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/sny8gnzk

我们把染色后效果相同的矩形当成相同的，因为它们只会对答案贡献一次。

若某个矩形的最上方一排全部为黑色，那么可以将这个矩形去掉最上方一排，效果仍是相同的。最下方一排、最左边一列、最右边一列的情况亦然。

因此，一个矩形是效果相同的矩形中最小的，当且仅当，其最上方一排、最下方一排、最左边一列、最右边一列都有白色。

又，什么都不操作也是一种答案，因此，答案为这样的矩形数量 $+1$。

那么如何计算这样的矩形数量呢？

预处理 $next_{i,j}$ 表示第 $i$ 行中，第 $j$ 列至第 $m$ 列中，是白色的最靠前的一个。即，$\min \limits_{a_{i,x}=.} x$。

我们枚举矩形的上边 $i$ 和下边 $j$，先求出哪些列是可以作为左边或者右边的。即，求哪些列的第 $i$ 行至第 $j$ 行含白色。

二维前缀和可判断该列的第 $i$ 行至第 $j$ 行是否含白色。

然后，前缀和处理数组 $pre_k$ 表示第 $1$ 列到第 $k$ 列中可作为左边或者右边的数量。

于是我们枚举可以作为左边的 $k$，可以作为右边的数量为 $pre_m-pre_{\max(next_{i,k},next_{j,k})-1}$。

注意到这样的时间复杂度是 $\Omicron(n^2m)$ 的。当 $n>m$ 时，我们把矩阵翻一下就好了。所以时间复杂度是 $\Omicron(nm\min(n,m))\le\Omicron(nm\sqrt{nm})$ 的。可以通过。

:::info[code]
```cpp line-numbers
#include<iostream>
#include<cstdio>
#include<vector>
#include<cmath>
#include<cstring>
using namespace std;
int n,m,w_pre[200005];
char s[200005];
vector<int> a[200005],w_sum[200005],w_next[200005];
long long w_ans;
int w_Sum(int x_0,int y_0,int x_1,int y_1)
{
	return w_sum[x_1][y_1]-w_sum[x_1][y_0-1]-w_sum[x_0-1][y_1]+w_sum[x_0-1][y_0-1];
}
int main()
{
	scanf("%d %d",&n,&m);
	for(int i=0;i<=min(n,m);i++)
	{
		for(int j=0;j<=max(n,m)+1;j++)
		{
			a[i].push_back(0);
			w_sum[i].push_back(0);
			w_next[i].push_back(0);
		}
	}
	for(int i=1;i<=n;i++)
	{
		scanf("%s",s+1);
		for(int j=1;j<=m;j++)
		{
			if(n<=m)
				a[i][j]=(s[j]=='.');
			else
				a[j][i]=(s[j]=='.');
//			printf("%d ",a[i][j]);
		}
//		printf("\n");
	}
	if(n>m)
		swap(n,m);
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
//		{
//			printf("i=%d,j=%d\n",i,j);
//			printf("i-1,j:%d\n",w_sum[i-1][j]);
//			printf("i,j-1:%d\n",w_sum[i][j-1]);
//			printf("i-1,j-1:%d\n",w_sum[i-1][j-1]);
			w_sum[i][j]=w_sum[i-1][j]+w_sum[i][j-1]-w_sum[i-1][j-1]+a[i][j];
//			printf("i,j:%d %d\n",w_sum[i][j],a[i][j]);
//		}
		w_next[i][m+1]=m+1;
		for(int j=m;j;j--)
		{
			if(a[i][j])
				w_next[i][j]=j;
			else
				w_next[i][j]=w_next[i][j+1];
		}
	}
	for(int i=1;i<=n;i++)
	{
		for(int j=i;j<=n;j++)
		{
//			printf("i=%d,j=%d\n",i,j);
			for(int k=1;k<=m;k++)
			{
				if(w_Sum(i,k,j,k))
//				{
					w_pre[k]=1;
//					printf("%d ",k);
//				}
				else
					w_pre[k]=0;
				w_pre[k]+=w_pre[k-1];
			}
//			printf("\n");
			for(int k=1;k<=m;k++)
			{
				if(w_pre[k]==w_pre[k-1])
					continue;
				if(w_next[i][k]==m+1||w_next[j][k]==m+1)
					continue;
//				printf("ans+=p[%d]-p[%d]",m,max(w_next[i][k],w_next[j][k])-1);
				w_ans+=w_pre[m]-w_pre[max(w_next[i][k],w_next[j][k])-1];
//				printf("=%d-%d\n",w_pre[m],w_pre[max(w_next[i][k],w_next[j][k])-1]);
			}
		}
	}
	w_ans++;
	printf("%lld",w_ans);
	return 0;
}
```
:::

---

### 题解 5：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：manboo（UID 1276888）
- 发布时间：2026-09-13 09:21
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kfzt6q1e

本体的难点在于如何去重。把操作后网格相同的矩形归为一类，称其为等价的，它们只能对答案贡献一次。

考虑将同一类的贡献归到最小的矩形。什么情况下最小呢？若某个矩形的最上方一排全部为黑色，那么可以将这个矩形去掉最上方一排，仍然是等价的。最下方一排、最左边一列、最右边一列同理。

因此，一个矩形是等价的矩形中最小的，当且仅当其最上方一排、最下方一排、最左边一列、最右边一列都有白色。

因此，答案为这样的矩形数量加一（因为不进行任何操作的原图没有算上）。

关于矩形，通常有两种做法：枚举左上角，统计右下角；枚举上下界，统计左右界。前者的时间复杂度是不优的，考虑后者。

不难发现，由于 $H \times W \le 2 \times 10^5$，故 $\min(H, W) \le \sqrt{2 \times 10^5}$。钦定 $H$ 是较小者，因为网格可以旋转。

那么，枚举上下界的时间复杂度为 $O(H^2)$。接下来考虑统计左右界，应该是无法做到 $O(1)$ 的，那么就只能 $O(W)$ 的去做，总时间复杂度应为 $O(H^2\times W) \approx \left(2 \times 10^5\right)^{\frac{3}{2}}$。

令上下界为 $u, d$。首先，可以在枚举 $d$ 的同时求出 $valid_j$ 表示第 $u$ 排至第 $d$ 排内部，第 $j$ 列是否有白色，即第 $j$ 列是否合法。令 $cnt_j = \sum\limits_{i = j}^{W} valid_i$ 表示第 $j$ 列及之后的合法列数量。

对于左界 $l$，其右界 $r$ 必须满足：第 $u$ 排和第 $d$ 排，在区间 $[l, r]$ 都有白色。因此，$r$ 必然构成一段后缀区间，而且这个后缀区间的左端点是随着 $l$ 递增而单调不下降的。

因此，可以双指针，得到对于左界 $l$，其右界的后缀区间的左端点。

此外，注意左右界还要满足 $valid_l = valid_r = 1$。因此，对于合法的左界 $l$，设其合法的右界的后缀区间的左端点为 $r'$，则对答案贡献 $cnt_{r'}$。

更新 $valid$、求 $cnt$、双指针，都是 $O(W)$ 的。故最终时间复杂度为 $O(H \times W \times \min(H, W))$。

```c++
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr), cout.tie(nullptr);
	int h, w; cin >> h >> w;
	vector<vector<char>> s;
	if(h <= w){
		s.resize(h + 2, vector<char>(w + 2));
		for(int i = 1; i <= h; i++)
			for(int j = 1; j <= w; j++)
				cin >> s[i][j];
	}
	else{
		swap(h, w), s.resize(h + 2, vector<char>(w + 2));
		for(int j = w; j >= 1; j--)
			for(int i = 1; i <= h; i++)
				cin >> s[i][j];
	}
	long long ans = 1ll;
	for(int u = 1; u <= h; u++){
		vector<bool> valid(w + 2, false);
		for(int d = u; d <= h; d++){
			for(int j = 1; j <= w; j++) if(s[d][j] == '.') valid[j] = true;
			vector<int> cnt(w + 2, 0);
			for(int j = w; j >= 1; j--) cnt[j] = cnt[j + 1] + valid[j];
			int ur = 0, dr = 0;
			for(int l = 1; l <= w; l++)
				if(valid[l]){
					if(ur < l) while(s[u][++ur] == '#' && ur <= w);
					if(dr < l) while(s[d][++dr] == '#' && dr <= w);
					ans += cnt[max(ur, dr)];
				}
		}
	}
	cout << ans;
	return 0;
}
```

---

### 题解 6：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：chrispang（UID 786127）
- 发布时间：2026-09-14 12:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ohc35zst

题目给出数据范围 $nm \le 2\times 10^5$，容易联想到一种根号复杂度算法。

若 $m > n$，我们可以将网格行列转置，从而保证 $m \le \sqrt{nm} \le \sqrt{2\times 10^5} \approx 450$。

我们枚举操作矩形的左右列边界，即列区间 $[c_1, c_2]$。

为了避免重复统计（保证极小性），矩形的四条边上必须都至少包含一个原本的白格。因此，矩形的上下边界行在 $[c_1, c_2]$ 范围内必须存在白点。若第 $i$ 行在 $[c_1, c_2]$ 范围内存在白点，我们便将其加入集合 $S$ 中。

对于 $S$ 中的元素（即所有合法的候选行），记录它们在第 $c_1$ 列和第 $c_2$ 列上是否为白点，分别用布尔数组 `AF` 与 `BF` 表示。

接下来在 $S$ 中选取上、下边界行：
我们从后往前枚举上边界行在 $S$ 中的下标 $i$：
- 动态维护当前行及**下方**在第 $c_1$ 列最近的白点下标 $nA$；
- 以及在第 $c_2$ 列最近的白点下标 $nB$。

为了保证矩形的左、右边界也至少包含一个白点，所选的下边界必须同时覆盖到 $nA$ 和 $nB$。因此合法的最小下边界下标为 $j = \max(i, \max(nA, nB))$。
若 $j < |S|$，则从 $j$ 到 $|S|-1$ 均可作为合法的下边界，贡献的方案数为 $|S| - j$。

注：最后答案需加上不进行任何操作的 $1$ 种初始局面；同时注意回溯清空相关数组，避免直接使用 `memset` 退化复杂度。

**时间复杂度**：$\mathcal{O}(nm \cdot m) = \mathcal{O}(nm\sqrt{nm})$，最大运算量约为 $2\times 10^5 \times 450 \approx 9\times 10^7$，可以通过。

[Code](https://atcoder.jp/contests/abc475/submissions/79226357)。

---

本文由 AI Studio 参与润色文章，保证本人贡献不小于 AI Studio 的贡献。

---

### 题解 7：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：CuteLightningBall（UID 920406）
- 发布时间：2026-09-14 14:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wlunic9o

一种非常常用的，避免算重的方法就是加限制。比如这个题，限制被操作的矩形区域里，四个边框上各有至少一个白点。计数这个东西，就是对的。因为如果不满足限制，就可以用被它包含的更小的矩形达到同样的效果。而同样效果的所有操作方式只会被算一次。

套路的，由于 $nm \leq 2 \times 10^5$，其中必有一个小于 $\lceil \sqrt {2 \times 10^5} \rceil$。所以钦定 $n \leq m$，如果不满足就转置矩阵。然后枚举上下边框所在行，有 $O(n^2)$ 种。然后通过前缀和判断哪些列上有白点。从后往前扫，假如这个点是左边框，右边框就在上下两边框中都有白点的时候取到，分别记一下上下两边框中距离左边框最近的白点所在的列。右边框的合法位置个数后缀和算一下就好了。

时间复杂度 $O(n^2m)$，在 $(2 \times 10^5)^{1.5}$ 级别。

---

### 题解 8：[ABC475F]Rectangle Filling

- 作者：UltraRT（UID 678221）
- 发布时间：2026-09-12 23:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nl88ueae

## 题目大意
有一个 $H$ 行 $W$ 列的网格，每个格子初始被涂成白色或黑色，最多执行一次以下操作：

选择一个矩形区域，并将该区域内的所有格子涂黑。

求最终可能得到的网格状态数。
## 分析
我们可以枚举矩形的行范围 $[h_1,h_2]$，然后考虑在这个行范围内，选择列范围 $[w_1,w_2]$ 会涂黑哪些白色格子。对于这一行范围，我们可以处理出每一列是否有白色格子，并将其记录在数组内。

现在考虑列范围左边界的情况，显然需要使左边界 $w_1$ 含有白色格子。否则其涂黑的情况就等价于从更右边的有白色的列开始的情况，这样就会重复。

现在固定了 $h_1,h_2,w_1$，我们还需要选择右边界 $w_2$。但并不是任意 $w_2\ge w_1$ 都会产生新的状态。稍加分析我们就可以发现当 $h_1,h_2$ 都必须至少有一个白色格子被涂黑时才会出现新状态，否则我们可以把 $h_1$ 下移，得到相同的涂黑集合，造成重复计数。因此我们需要预处理 $nxt_{i,j}$，表示第 $i$ 行从第 $j$ 列开始向右的第一个含有白色格子的列号，那么显然 $w_2$ 的下界为：
$$tmp=max(w_1,nxt_{h_1,w_1},nxt_{h_2,w_1})$$
接下来准备计算贡献。容易发现如果从 $tmp$ 扩展到一个新的有白色格子的列，就会多涂黑至少一个白色格子，就属于不同的方案，需要被累加到答案中。因此，行范围 $[h_1,h_2]$ 贡献的数量应该为从 $n$ 到 $tmp$ 中所有含有白色格子的列的数量总和。可以用后缀和快速处理。

不要忘记答案最终还有一个网格本身（不操作）。
## 实现
注意 $ans$ 要开 long long。
```cpp line-numbers
void solve(){
   if(n>m){
     //请自行交换行与列
   }
   vector<vector<int>>nxt(n,vector<int>(m+1,m));//用静态数组可能会爆空间
   for(int i=0;i<n;i++){//处理nxt数组
      nxt[i][m]=m;
      for(int j=m-1;j>=0;j--){
         if(a[i][j]=='.')nxt[i][j]=j;
         else nxt[i][j]=nxt[i][j+1];
      }
   }
   int whitecol[N],suf[N];
   for(int h1=0;h1<n;h1++){
      memset(whitecol,0,sizeof whitecol);
      for(int h2=h1;h2<n;h2++){
         for(int j=0;j<m;j++){
            if(a[h2][j]=='.')whitecol[j]=1;
         }
         suf[m]=0;
         for(int j=m-1;j>=0;j--){//后缀和
            suf[j]=suf[j+1]+whitecol[j];
         }
         for(int w1=0;w1<m;w1++){
            if(!whitecol[w1])continue;
            int tmp=max({w1,nxt[h1][w1],nxt[h2][w1]});
            if(tmp<m){//如果右边界在矩阵区间内就累加答案
               ans+=suf[tmp];
            }
         }
      }
   }
   cout<<ans+1;//别忘了+1
}
```

---

### 题解 9：AT_abc475_f Rectangle Filling题解

- 作者：sword7level（UID 907430）
- 发布时间：2026-09-12 22:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jlmbtrul

### 题意：
给定一个 $H$ 行 $W$ 列的网格，一开始有黑白颜色，用 `.` 表示白色，用 `#` 表示黑色。你有且只能做一次操作，可以将一个矩形中所有格子全部染成黑色。问总共可以染成多少种本质不同的网格图。
### 题目分析：
题目相当于是选择所有矩形染色后的结果去重后的个数。我们相当于是要对于每种情况的网格保留一种矩形，我们考虑若矩形一条边上全是黑格，那么染或不染都是一样的，这个矩形可以有之前的矩形扩展而来，那么这个矩形就是重复的不会增加贡献。那么问题转化为我们就可以只计算矩形所有边都不全为黑色的矩形个数。

观察数据范围 $H\times W\leq 2\times 10^5$，我们不可能枚举所有矩形。我们考虑枚举矩形行上界和下界，我们用一个数组记录每列是否有白色，用数学的方法计算答案。我们记录有白色的列的个数，只能以这些列作为左边界和右边界，很显然设 $K$ 为这样的列的个数，方案数即为 $\frac{K\times(K+1)}{2}$。

因为这样的矩形若上边界和下边界全为黑一样不合法，我们需要减去这样的情况。我们相当于是要减去左边界和右边界合法的情况中，上边界或下边界不合法情况的并集，那么可以容斥。很显然设 $A$ 为上边界不合法情况，$B$ 为下边界不合法情况，$C$ 为上下边界均不合法的情况，并集即为 $A+B-C$。

如何计算这个不合法情况，我们以上界不合法情况为例，连续合法列上界均为黑的矩形个数即为上界不合法情况，我们可以线性扫，记录合法列连续黑每一段的长度，假设这一段长度为 $L$，那么对不合法方案数的贡献即为：
$$\frac{L\times(L+1)}{2}=1+2+\cdots +L$$
在过程中加起来即可。下界不合法和都不合法同理。

此时我们发现我们每次枚举上下界还需枚举一整行，时间复杂度为 $O(H^2W)$ 的，$H$ 可能很大那么会超时。很显然枚举上下界和左右界本质是一样的，我们就枚举较小的那部分，就能将时间复杂度控制在 $O(HW\sqrt{HW})$，可以通过本题。

### 代码：
```cpp

#include<bits/stdc++.h>
using namespace std;
#define ll long long
int h,w;
signed main(){
	// step 1、读题、声明变量
	cin.tie(0);cout.tie(0);
	ios::sync_with_stdio(false);
	// step 2、输入
	cin>>h>>w;
	vector<string> s(h);
	for(int i=0;i<h;i++) cin>>s[i];
	// step 3、处理
	if(h>w){
		vector<string> t(w,string(h,' '));
		for(int i=0;i<h;i++){
			for(int j=0;j<w;j++) t[j][i]=s[i][j];
		}
		s=move(t);
		swap(h,w);
	}
	vector<vector<bool>> wh(h,vector<bool>(w,false));
	for(int i=0;i<h;i++){
		for(int j=0;j<w;j++) if(s[i][j]=='.') wh[i][j]=true;
	}
	ll ans=1;
	for(int r1=0;r1<h;r1++){
		vector<bool> chw(w,false);
		for(int r2=r1;r2<h;r2++){
			for(int c=0;c<w;c++){
				if(wh[r2][c]) chw[c]=true;
			}
			ll k=0,ntop=0,ltop=0;
			ll nb=0,lb=0,nbot=0,lbot=0;
			for(int c=0;c<w;c++){
				if(!chw[c]) continue;
				++k;
				bool top=wh[r1][c];
				bool bottom=wh[r2][c];
				if(!top){
					++ltop;
					ntop+=ltop;
				}else ltop=0;
				if(!bottom){
					++lb;nb+=lb;
				}else lb=0;
				if(!top && !bottom){
					++lbot;nbot+=lbot;
				}else lbot=0;
			} 
			ll tot=k*(k+1)/2;
			ll val=tot-ntop-nb+nbot;
			ans+=val;
		}
	}
	// step 4、输出
	cout<<ans;
	return 0;
}
```

---

### 题解 10：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：zhonghongyi_（UID 1141349）
- 发布时间：2026-09-14 08:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v95gvtrk

## Sol：
在开始前，我们先定义一个概念：**有意义的操作**。

有意义的操作：我们选择操作一个矩阵，那么不存在该矩阵的一个子矩阵，使得这两次操作之后的局面相同。如下图，红色矩阵就是一次无意义的操作，因为可以用蓝色覆盖。
![image.png](https://cdn.luogu.com.cn/upload/image_hosting/744bkwlj.webp)

那现在问题就变成了统计有多少个有意义的操作。

不难发现，一次有意义的操作选择的矩形就是四条边都有白色方格的矩形，那么问题就转化成了对这样的矩形计数。

那我们就可以枚举上下边界，再枚举右边界，然后怎么统计呢？我们可以采用类似双指针的思想。我们保存离右边界最近的 $0$，这样就可以保证上下边界都有 $0$ 了。对于左边界的选择我们可以使用前缀和判断是否有 $0$。

时间复杂度为 $O(H^{2}W)$，我们假设 $H\le W$ 那么$H\le \sqrt {10^{5}}$，足以通过。如果 $H\le W$ 那就给他旋转过来再处理。

---

### 题解 11：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：BennyT（UID 962598）
- 发布时间：2026-09-13 15:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0j68kw7v

# 题解：AT\_abc475\_f \[ABC475F] Rectangle Filling

## 思路

设一个矩形涂色方案是有效的当且仅当这个矩形无法被更小的矩形替代（即涂色方案一致），那么答案就是有效的矩形数量加一（还有不涂）。

考虑一个矩形什么情况下是可以被替代的，当且仅当这个矩形的第一行，第一列，最后一行，最后一列都至少存在一个白格子，如果存在的话就可以被剔除一行 / 一列的矩形替代。

注意到题目数据范围是 $h\times w\le2\times 10^5$，考虑根号分治。

先钦定 $h \le w$，那么考虑枚举一个矩阵的第一行和最后一行，然后再统计之中有多少个矩阵是满足条件的。

确定好矩阵的行后，尝试从左到右依次枚举矩阵的每一列。

先将所有整列是黑色的列剔除，这样就只需要考虑第一行和最后一行了。

![](https://cdn.luogu.com.cn/upload/image_hosting/81ncb8ov.webp)

如图，黑色是整个矩阵，蓝色是当前枚举的行，红色是当前枚举到的最后一列（即列的右端点），黄色是当前枚举到的第一行和最后一行，设 $la1,la2$ 分别为第一行和最后一行中当前最靠右的白色格子（包括当前列的），那么由于要保证第一行和最后一行至少要出现一个白格子，所以可以选的列的左端点的数量就是 $\min(la1,la2)$ 了。

这样这题就做完了，时间复杂度 $O(hw\min(h,w))$。

## 代码

```cpp
#include<bits/stdc++.h> 
using namespace std;
typedef long long ll;
int n,m; // 网格的行数和列数 
vector<int> a[200010],tot[200010]; // a记录是否为白格(1为白,0为黑)，tot为列方向的前缀和
int main(){
	ios::sync_with_stdio(0); 
	cin.tie(0); 
	cin>>n>>m; // 读入原始行数 n 和列数 m
	if(n<=m){ // 保证后续枚举的维度 n 是较小的那个，实现 O(HW * min(H,W)) 的复杂度
		for(int i=1;i<=n;i++){ 
			string s; 
			cin>>s; 
			s=" "+s; 
			a[i].resize(m+1);tot[i].resize(m+1);
			for(int j=1;j<=m;j++)a[i][j]=s[j]=='.';
		}
	}
	else{ // 如果 n > m，则进行矩阵转置读取，保证后续枚举的 n 始终是 min(H, W)
		swap(n,m);
		for(int i=1;i<=n;i++){ 
			a[i].resize(m+1);
			tot[i].resize(m+1);
		}
		for(int i=1;i<=m;i++){ 
			string s;
			cin>>s; 
			s=" "+s; 
			for(int j=1;j<=n;j++)a[j][i]=s[j]=='.'; // 注意这里的 n 和 m 不要搞混了
		}
	}
	for(int i=1;i<=n;i++){ // 计算每一列的前缀和
		for(int j=1;j<=m;j++){
			tot[i][j]=tot[i-1][j]+a[i][j]; // 列方向的前缀和
		}
	}
	ll ans=1; // 初始答案为 1，代表“不进行任何涂色操作”的初始状态
	for(int l=1;l<=n;l++)for(int r=l;r<=n;r++){ // 枚举矩形的上边界 l 和下边界 r
		ll la1=0,la2=0; // la1 记录第 l 行最靠右的白格对应的“有效列索引”，la2 记录第 r 行的
		for(int i=1,now=1;i<=m;i++,now++){ // i 为实际列号，now 为剔除全黑列后的“有效列索引”
			if(tot[r][i]-tot[l-1][i]==0){ // 如果第 i 列在 [l, r] 行范围内全是黑格 (前缀和差为 0)
				now--; // 抵消 for 循环头部中的 now++，保持有效列索引不变
				continue; // 跳过该列，因为全黑列既不能作为边界，也不影响行内是否有白格
			}
			if(a[l][i])la1=now; // 如果第 l 行第 i 列是白格，更新 la1 为当前有效列索引
			if(a[r][i])la2=now; // 如果第 r 行第 i 列是白格，更新 la2 为当前有效列索引
			ans+=min(la1,la2); // 累加合法左端点的数量
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 12：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：Antarctica_Oabaijnaw（UID 939957）
- 发布时间：2026-09-13 19:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0mdg6fml

水题。

首先经典 $H\times W\le 2\times 10^5$，遂当 $H\le W$ 时不变，$H>W$ 时直接旋转 90 度即可。这样我们就把较小的一维固定在了 $H$。令 $n=H\times W$，显然 $H\le \sqrt n$。

考虑如何刻画一个新的网格状态。因为只能操作一次，我们从矩形的方向上考虑。显然这个矩形包含的网格里至少需要有 `.`，不然根本没变化。然后我们发现，如果某个矩形最上一行、最下一行、最左一列或最右一列中没有出现 `.`，那么显然涂黑这个矩形产生的网格状态可以被一个更小的矩形替代，那么这个矩形就没用了。

反之，如果一个矩形，最上一行、最下一行、最左一列与最右一列中都出现了 `.`，那么涂黑这个矩形会产生新状态需要计数。于是问题转化为求四边都存在 `.` 的矩形的数量 + 1。（因为不操作的网格状态也算）

显然我们需要枚举 $H_l$ 和 $H_r$。固定 $H_l$，在 $H_r$ 向下扩展的过程中，显然只有出现了 `.` 的列才可能作为 $W_l$ 和 $W_r$。显然可以用个 $cnt_i$ 计数每一列，$H_r$ 扩展的时候更新即可。随后处理出 $cnt_i$ 非 0 的列作为 $W_l$ 和 $W_r$ 的候选列。当然直接枚举 $W_l$ 和 $W_r$ 会 GG 的，于是我们考虑固定 $W_l$，再看怎么找 $W_r$。对于一组合法的 $W_l$ 和 $W_r$，必然满足第 $H_l$ 和第 $H_r$ 行的 $[W_l,W_r]$ 列中都存在 `.`。于是可以预处理一个 $rdot_{i,j}$ 表示 $(i,j)$ 右侧第一个 `.` 在哪一列，当然如果 $(i,j)$ 自己就是 `.` 那就是 $j$。显然对于一个 $W_l$ 其 $W_r$ 需要满足 $W_r\ge max(rdot_{H_l,W_l},rdot_{H_r,W_l})$。于是二分即可。

时间复杂度 $O(H^2W\log W)\to O(n\sqrt n \log W)$，显然非常友好。

不过我只想知道为什么我 E 的 bitset 只 T 了一个点。

```cpp
#include<bits/stdc++.h>
#define int  long long
using namespace std;
int h,w;
string s[200005],tmp[200005];
int cnt[200005];
vector<int>rdot[505];
signed main(){
	cin>>h>>w;
	for(int i=1;i<=h;i++)cin>>s[i],s[i]=' '+s[i];
	if(h>w){
		for(int i=1;i<=w;i++)tmp[i].resize(h+1);
		for(int i=1;i<=h;i++){
			for(int j=1;j<=w;j++)tmp[j][h-i+1]=s[i][j];
		}
		for(int i=1;i<=w;i++)s[i]=tmp[i];
		swap(h,w);
	}
	for(int i=1;i<=h;i++){
		rdot[i].resize(w+1,0);
		for(int j=w;j>=1;j--){
			if(s[i][j]=='.')rdot[i][j]=j;
			else if(j<w)rdot[i][j]=rdot[i][j+1];
		}
	}
	int ans=0;
	for(int li=1;li<=h;li++){
		for(int i=1;i<=w;i++)cnt[i]=0;
		for(int ri=li;ri<=h;ri++){
			for(int j=1;j<=w;j++)cnt[j]+=(s[ri][j]=='.');
			vector<int>pos;
			for(int j=1;j<=w;j++){
				if(cnt[j])pos.push_back(j);
			}
			int len=pos.size();
			for(int i=0;i<len;i++){
				int x=pos[i];
				if(rdot[li][x]==0||rdot[ri][x]==0)continue;
				int mr=lower_bound(pos.begin(),pos.end(),max(rdot[li][x],rdot[ri][x]))-pos.begin()+1;
				ans+=(len-mr+1);
			}
		}
	}
	cout<<ans+1;
}
```

---

### 题解 13：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：Chegada_（UID 1837172）
- 发布时间：2026-09-13 06:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/h2fuxzkg

## Solution
太板了。

大概意思就是给定一个 $H \times W$ 的网格图，每个格子为白色或黑色。你可以选择至多一个矩形区域，将其内部的所有格子全部涂成黑色。求通过这种操作最终能够得到多少种不同的网格状态。


我们可以枚举矩形区域的上边界 $u$ 和下边界 $d$（$1 \le u \le d \le H$）。当上下边界固定时，问题转化为在列方向上选择一段连续的区间 $[l, r]$，使得该矩形区域内的所有白格子都能被覆盖，且不产生“多余的不合法覆盖”。

那么我们可以：

- 首先比较 $H$ 和 $W$ 的大小。如果 $H > W$，为了保证枚举的复杂度更优，可以将网格进行转置，使得较小的一维作为行高。
- 进行容斥，对于固定的上下边界 $(u, d)$，统计有哪些列必须被覆盖（即区间内原本含有白格子的列）。通过预处理每一列的白格子前缀和，可以利用容斥原理快速计算出满足条件的左右列区间 $[l, r]$ 的数量。
- 总的计算利用了连续段的组合数公式，结合上边界限制 $U$、下边界限制 $D$ 以及两者的并集的不合法情况进行减法容斥，最后累加所有可能矩形的贡献，再加上不进行任何操作的原状态（共 $1$ 种）。

## 复杂度
* **时间复杂度**：$\mathcal{O}(\min(H, W) \cdot H W)$。
* **空间复杂度**：$\mathcal{O}(H \times W)$。

---

### 题解 14：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：hanyu0722（UID 937522）
- 发布时间：2026-09-13 11:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v0sakh4v

::::info[思考一]{open}
明确一下**有效**的定义，后面会用。对于任意一种涂色后的可能状态，一个矩形**有效**当且仅当它是最小的矩形使得涂色后能到达该状态。

这样定义之后，最终答案就是所有**有效**的矩形个数加一（因为不涂色也是一种状态）。因此接下来我们设法求出**有效**的矩形个数即可。
::::

::::info[思考二]{open}
先来说结论：一个矩形**有效**，当且仅当它的上下左右四条边上均有白色格。

这个的证明也很简单，假设其有一条边上没有白色格，那么这个矩形删去这条边后得到的更小的矩形也会满足条件。那么原来的矩形就不是最小的，违反了定义，所以其四条边上必须均有白色格。
::::

::::info[思考三]{open}
那么问题就转化为了求所有四条边上均有白色格的矩形个数。

不论如何，我们必须去枚举它的两条边，例如上下边。左右边可以通过前缀和等方式来达到扫一遍就能统计所有答案。

那么时间复杂度就是 $\mathcal{O}(H^2W)$。

我们可以通过转动原数组的方式使得行数小于列数。所以时间复杂度就变成了 $\mathcal{O}(HW\min(H,W))$。极限情况大致为 $9\times10^7$，可以通过。
::::

::::info[具体实现]{open}
首先先枚举这个矩形的上下两条边。然后从左向右扫一遍，令当前扫到的边为矩形的右边。每次查询有多少个矩形的左边使得这个矩形满足条件。

如果这个右边都没有白色格，那一定不存在一个左边使得满足条件。以下不再讨论这种情况。

令 $l1,l2$ 分别表示上下边最后一次出现白色格的列。那么只有矩形的左边所在的列 $\le\min(l1,l2)$ 时，才会使得这个矩形可能符合条件。

每次查询有多少个矩形的左边，满足其上面有一个白色格，且所在的列 $\le\min(l1,l2)$。可以用前缀和优化。

每一列是否有白色格可以动态更新。
::::

可能讲的有点不清楚，可以结合代码理解。

::::info[代码]
```cpp
#include<bits/stdc++.h>
#define int long long 
#define N 200005
using namespace std;
int n,m,ans=1;
vector <bool> g[N];
int a[N],s[N]; 
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	
	cin>>n>>m;
	for (int i=0;i<=min(n,m);i++) for (int j=1;j<=max(n,m);j++) g[i].push_back(0);
	for (int i=1;i<=n;i++){
		for (int j=1;j<=m;j++){
			char c;
			cin>>c;
			if (n<=m) g[i][j]=(c=='.');
			else g[j][i]=(c=='.');
		}
	}
	if (n>m) swap(n,m);
	for (int i=1;i<=n;i++){
		for (int j=1;j<=m;j++) a[j]=s[j]=0;
		for (int j=i;j<=n;j++){
			int l1=0,l2=0,cnt=0;
			for (int k=1;k<=m;k++){
				if (g[j][k]) a[k]=1;
				if (a[k]) ++cnt;
				s[k]=cnt;
				if (g[i][k]) l1=k;
				if (g[j][k]) l2=k;
				if (a[k]) ans+=s[min(l1,l2)];
			}
		}
	}
	cout<<ans;
	return 0;
} 
```

::::

---

### 题解 15：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：ingo_dtw（UID 1359427）
- 发布时间：2026-09-16 21:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r7gaxe2r

容易想到什么时候才是不重复的贡献，那就是这一次选择的矩形存在一个新的白格子在以前选择的矩形内不存在，那么这个选择就是一个新贡献。

于是答案变为统计有多少个在原图矩形内四条边都至少有一个白格子的矩形。

假设我们现在枚举到了第 $u$ 和 $d$ 行，考虑统计这里面有多少个不同的四条边都至少包含一个白格子的矩形。

令 $has_j$ 表示在 $[u,d]$ 这个范围内，$j$ 这一列是否存在白格子，在统计一个 $up$ 和 $dw$ 表示在 $u$ 这一行中最后一个白格子在哪里，$dw$ 则在 $d$ 这一行，再令 $pre_i=\sum_{j=1}^{i} has_j$ 那么对于高为 $u$ 底为 $d$ 右边界为 $r$ 的一个矩形，我们的答案为 $pre_{\min\{dw,up\}}$。

最后别忘了答案 $+1$ 因为什么也不动也是一种方案。

因为题目给的数据范围为 $n\times m\le2\times 10^5$ 而这样做的时间复杂度最坏为 $\mathcal{O}(n^2m)$ 最坏是被卡掉了的，所以当 $n>m$ 的时候交换 $n,m$ 并翻转一下矩形就行了。

生气的是赛后一分钟过了/fn

:::success[[Ac Code](https://atcoder.jp/contests/abc475/submissions/79228305)]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#ifdef __linux__
#define gc getchar_unlocked
#define pc putchar_unlocked
#else
#define gc _getchar_nolock
#define pc _putchar_nolock
#endif
#define int long long
#define _ read<int>()
#define rint register int
inline bool blank(const char &x)
{
    return !(x^13)||!(x^9)||!(x^32)||!(x^10);
}
template<class T>inline T read()
{
    T r=0,f=1;char c=gc();
    while(!isdigit(c))
    {
        if(c=='-') f=-1;
        c=gc();
    }
    while(isdigit(c)) r=(r<<1)+(r<<3)+(c^48),c=gc();
    return f*r;
}
inline void out(rint x)
{
    if(x<0) pc('-'),x=-x;
    if(x<10) pc(x+'0');
    else out(x/10),pc(x%10+'0');
}
inline void read(char &x)
{
    for(x=gc();(x^-1)&&blank(x);x=gc());
}
const int N=2e5+5;
vector<string>s;
bitset<N> has;
int pre[N];
signed main()
{   
    rint n=_,m=_,ans=0;
    s.resize(n+1);
    for(rint i=1;i<=n;++i)
    {
        cin>>s[i];
        s[i]=' '+s[i];
    }
    if(n>m)
    {
        vector<string>t(m+1,string(n+1,'#'));
        for(rint i=1;i<=n;++i)
        {
            for(rint j=1;j<=m;++j)
            {
                t[j][i]=s[i][j];
            }
        }
        swap(n,m);
        s.swap(t);
    }
    for(rint u=1;u<=n;++u)
    {
        has=0;
        for(rint d=u;d<=n;++d)
        {
            rint up=-1,down=-1;
            for(rint r=1;r<=m;++r)
            {
                has[r]=has[r]|(s[d][r]=='.');
                if(s[u][r]=='.') up=r;
                if(s[d][r]=='.') down=r;
                
                pre[r]=pre[r-1]+has[r];
                if(!has[r]||min(up,down)<0) continue;
                ans+=pre[min(up,down)]; 
            }
            memset(pre,0,(m+1)*sizeof(int));
            
        }
    }
    out(ans+1);
    return 0;
}//穗穗平安~
```
:::

---

### 题解 16：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：EzSun（UID 1020531）
- 发布时间：2026-09-13 19:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j665pw0m

简单计数题。

考虑去怎样不重不漏地刻画一个合法的方案，直接计算很容易重复是因为存在很大一部分方案被重复计算了。我们可以直接钦定其在原矩阵中被影响到的最上和最下一行，即枚举行的区间，这样可以避免在行的选取上算重。

现在问题就在于如何在一个合理的时间内去处理出所有可能的方案。对于一列，如果其在上面枚举的区间中至少存在一个白色位置，我们称其为“有意义的”。那么一个区间的方案数就只与有意义的列数有关，可以 $O(1)$ 计算，处理有意义的列数也可以利用前缀和优化成 $O(m)$。总复杂度即为 $O(n^2 m)$。看着好像不能接受，但只要强制将矩阵横过来即可。

记得还要强制区间上下界必须被影响。操作也很简单，枚举右端点，双指针记录前面有意义的列数即可。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N = 2e5 + 7;
int n, m;
string s[N];
vector<int>suf[N];
int first[N];
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> n >> m;
    if(n < m){
        for(int i = 1; i <= n; i++) cin >> s[i], s[i] = '$' + s[i];
    }
    else{
        for(int i = 1; i <= n; i++) s[i] += '$';
        for(int i = 1; i <= n; i++){
            for(int j = 1; j <= m; j++){
                char c;
                cin >> c;
                s[j] += c;
            }
        }
        swap(n, m);
    }
    for(int i = 0; i <= m; i++) suf[0].push_back(0);
    for(int i = 1; i <= m; i++){
        suf[i].push_back(0);
        for(int j = 1; j <= n; j++){
            suf[i].push_back(suf[i][j - 1] + (s[j][i] == '.'));
        }
    }
    ll sum = 0;
    for(int i = 1; i <= n; i++){
        for(int j = i; j <= n; j++){
            int pd = 0, pu = 0, cnt = 0;
            for(int k = 1, r = 0; k <= m; k++){
                if(s[i][k] == '.') pu = k;
                if(s[j][k] == '.') pd = k;
                while(r + 1 <= min(pu, pd)){
                    r++;
                    if(suf[r][j] - suf[r][i - 1] > 0) cnt++;
                }
                if(suf[k][j] - suf[k][i - 1] > 0) sum += cnt;
            }
        }
    }
    printf("%lld\n", sum + 1);
    return 0;
}
```

---

### 题解 17：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：FHQ_Treap（UID 1120828）
- 发布时间：2026-09-13 12:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gbfzmi16

### 思路
观察到操作只能进行一次，所以最终黑格集合永远是原黑格集合交上操作矩形内的白格集合。

而不同状态的数量就是不同“矩形内的白格集合大小”的数量加上 $1$（空集，不操作）。

为了防止重复计数，对于一个白格集合，我们只能选择最小的包含这个集合的矩形，对于其它不是最小但也包含这个集合的矩形，我们不进行计数。

容易发现这样是不会重复计数的。

所以，问题变为：
> 计数有多少个矩形，其四条边上都至少有一个白格。

我们枚举上边界 $i$ 和下边界 $j$，设 $S_r$ 表示列 $r$ 在行区间 $[i,j]$ 中是否有白格，$A$ 表示第 $i$ 行的白格列集合，$B$ 表示第 $j$ 行的白格列集合。

固定右端点 $r$ 使得 $S_r = 1$，令：
- $a$ 表示 $A$ 中 $\le r$ 的最大列。
- $b$ 表示 $B$ 中 $\le r$ 的最大列。

因为我们要使得 $([l,r] \cap \N^+) \cap A \cap B \not= \varnothing$，所以 $l \le \min(a,b)$。

所以，对于每个 $r$，满足条件的 $l$ 的数量就是：
$$
\sum_{k = 1}^{\min(a,b)} S_k
$$
接下来就是时间复杂度的问题，显然时间复杂度为 $O(H^2 W)$，只要刻意构造数据使得 $H$ 远超于 $W$，那么时间复杂度就会直接爆炸。

显然我们的要求是矩阵的四条边上都得至少有一个白格，那么将矩阵进行旋转（即 $H' = W,W' = H$）并不会影响答案。

于是当 $H>W$ 时，我们对矩阵进行一次旋转，同时交换 $H$ 和 $W$，否则就不进行旋转。

这样就可以保证 $H' \le W'$，于是我们的时间复杂度就变成了 $O(HW \min(H,W))$。

> 令 $Q = HW$，就算出题人刻意构造数据使得 $H = W = \sqrt{Q}$（这样可以让 $\min(H,W)$ 最大化），时间复杂度也只是 $O(Q \sqrt{Q})$，足以通过。
:::success[Code]
代码里的变量和思路所说的有区别，请仔细甄别。
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll = long long;
int main()
{
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    int n,m;
    cin >> n >> m;
    vector<string>s(n);
    for(auto &ss:s)
    {
        cin >> ss;
    }
    if(n>m)
    {
        vector<string>t(m,string(n,'.'));
        for(int i = 0;i<n;++i)
        {
            for(int j = 0;j<m;++j)
            {
                t[j][i] = s[i][j];
            }
        }
        s = t;
        n^=m^=n^=m;
    }
    vector<vector<int>>pre(n,vector<int>(m,0));
    vector<vector<int>>w(n);
    for(int i = 0;i<n;++i)
    {
        w[i].reserve(m);
        int last = 0;
        for(int j = 0;j<m;++j)
        {
            if(s[i][j] == '.')
            {
                last = j+1;
                w[i].push_back(j+1);
            }
            pre[i][j] = last;
        }
    }
    ll ans = 1;
    vector<int>q(m+1);
    for(int i = 0;i<n;++i)
    {
        fill(q.begin(),q.end(),0);
        for(int j = i;j<n;++j)
        {
            for(int c:w[j])
            {
                q[c] = 1;
            }
            vector<int>pref(m+1,0);
            for(int k = 1;k<=m;++k)
            {
                pref[k] = pref[k-1]+q[k];
            }
            ll res = 0;
            for(int k = 1;k<=m;++k)
            {
                if(!q[k])
                {
                    continue;
                }
                int a = pre[i][k-1],b = pre[j][k-1],x = min(a,b);
                if(x>0)
                {
                    res+=pref[x];
                }
            }
            ans+=res;
        }
    }
    cout << ans;
    return 0;
}
```
:::
### 总结
对于给你少量种操作（但是只能操作少量次）问你最终有多少种序列或者矩阵的题目，我们可以分析一些性质，对题意进行转化，然后使用前缀和等技巧进行计数，如果是矩阵的题目且只保证 $Q \le 2 \times 10^5$ 同时时间复杂度还带 $W$ 或 $H$ 的，可以考虑矩阵旋转（前提是旋转之后不影响答案），使得 $H$ 或 $W$ 变成 $\min(H,W)$，从原本的 $Q$ 变成 $\sqrt{Q}$ 量级的（例如本题）。
> 其中 $Q = WH$。

---

### 题解 18：题解：AT_abc475_f [ABC475F] Rectangle Filling

- 作者：Fractured_Angel（UID 1523218）
- 发布时间：2026-09-13 11:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wa3qyka7

考虑如何刻画某个矩形有贡献。注意到，当四个边都有白矩形时这个矩形有贡献，因为如果有一个边没有白矩形，那么直接覆盖和里面一层覆盖效果完全一样。

那么问题就转化为统计四个边都有白矩形的矩形数量。但是似乎不好做。

注意到 $\min(n,m) \leq \sqrt {2 \times 10^5}$，考虑暴力一点的做法，枚举上下边界。然后再枚举右边界，那么合法的左边界可以前缀和预处理。直接做是 $O(n^2m)$ 的，$n > m$ 时转置一下即可做到 $O(nm \min(n,m))$，可以通过。

最后答案记得加上啥也不干的情况。

[Submission](https://atcoder.jp/contests/abc475/submissions/79201055)

---

