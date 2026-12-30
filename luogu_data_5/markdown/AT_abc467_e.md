# AT_abc467_e [ABC467E] Adjacent Sums (hard)

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 贪心, 排序, 前缀和, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc467_e

## 题目描述

> 注：C 题题干与 E 题完全相同，仅红色标注的约束条件有区别。

给定两个由 $0$ 以上、$M−1$ 以下整数构成的整数数列 $A=(A_1,A_2,\dots,A_N),B=(B_1,B_2,\dots,B_{N-1})$，$A,B$ 的长度分别为 $N$ 和 $N-1$。

你可以对数列 $A$ 执行任意次数下述操作：
- 任选一个满足 $1\le i \le N$ 的整数下标 $i$，将 $A_i$ 的值加 $1$。

请求出让数列 $A$ 满足以下条件时，所需要的最少操作总次数。题目保证在给定约束范围内，一定存在可行方案。

需要满足的条件：
- 对每一个 $i=1,2,\dots,N-1$，都有

$$(A_i + A_{i+1}) \bmod M = B_i$$

也就是 $A_i$ 与 $A_{i+1}$ 的和除以$M$，余数等于$B_i$。

## 输入格式

以下的形式输入：

> $N$ $M$  
> $A_1$ $A_2$ $\dots$ $A_N$  
> $B_1$ $B_2$ $\dots$ $B_{N-1}$

## 输出格式

一行一个整数，表示答案。

## 样例

### 样例输入 #1

```text
3 10
4 6 7
5 5
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
2 3
1 2
2
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
10 10
0 1 2 3 4 5 6 7 8 9
9 8 7 6 5 4 3 2 1
```

### 样例输出 #3

```text
40
```

## 提示

### 样例 1 解释

第 $1$ 次操作选择 $i=2$，数组变为 $A=(4,7,7)$。  
第 $2$ 次操作选择 $i=1$，数组变为 $A=(5,7,7)$。  
第 $3$ 次操作选择 $i=1$，数组变为 $A=(6,7,7)$。  
第 $4$ 次操作选择 $i=2$，数组变为 $A=(6,8,7)$。  
第 $5$ 次操作选择 $i=1$，数组变为 $A=(7,8,7)$。

$A_1+A_2=7+8=15,A_2+A_3=8+7=15$，满足题目条件。  
并且无法通过不超过 $4$ 次的操作达成该条件，因此答案是 $5$。

### 约束

- $ 2 \leq N \leq 2 \times 10^5 $
- $ \red{3\le M\le10^9} $
- $ 0 \leq A_i \leq M-1 $
- $ 0 \leq B_i \leq M-1 $
- 输入的数均为整数

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：AT_abc467_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-07-19 18:51
- 点赞：36
- 原文链接：https://www.luogu.com.cn/article/io9u8q2v

挺好的题。

我赛时其实没抱有做出来的期待来着（。但是过了就是很开心哇。涨分快乐。

上不了蓝其实一点也不快乐，都怪 D。

---

首先我们先看看 C 是怎么做的。我的 C 题做法是，枚举首位为 $0$ 和 $1$ 的两种情况，然后分别算代价，取 $\min$ 后就是最终答案。

容易发现题目这个设定在固定首位的情况下其他位是“一气呵成”的，也就是直接固定了的（这也是为什么 C 能这么做的原因）。但是这题的 $M$ 过于大了，一个个枚举肯定不行，我们需要更聪明的办法。

发现我们只需要从庞大的 $M$ 个可能方案中提取出尽可能少的“有效的”方案，就能大幅优化时间。那么，什么样的方案才算是“有效的”方案，也就是可能成为答案的方案呢？如果你这种变化方式变出的 $a'$ 数组对于任何 $i$ 都有 $a'_i \not= a_i$ 的话，这个方案就是“无效的”，因为在进行一些整体加减后让某个 $a'_i = a_i$ 一定能更优。那它连上去“打擂台”的机会都没有了，抛弃得了。

这样就把 $O(M)$ 数量级变成了 $O(n)$，这样确实可以逐个枚举了，但你枚举了这种方案情况后，你就没办法再 $O(n)$ 遍历一遍求代价了啊。怎么办呢？

我们研究变化量。先让首位为 $0$ 试试水，求出来一个数组 $u$ 表示首位为 $0$ 时的变化后的合法数组（显然是唯一的），并求出这个代价，记为 $alsum$（全局和）。如果你增加首位的值，那么其他位置的值大概是 `+ - + - + - + - ...` 这样一个变化图，奇数位置 $+$ 偶数位置 $-$ 这样子。

有了这样的变化趋势图，我们就可以针对 $a'_i = a_i$ 的每个 $i$ 计算其对应首位值 $t$。具体来讲，如果 $i$ 是奇数则 $t = a_i - u_i$ 否则 $t_i = u_i - a_i$（要对 $M$ 取模哦）。

得到了首位之后，我们就可以计算代价的变化量了！对于一个 $j$，我们对下标奇偶性分类讨论其代价变化量：

- $j$ 为奇数：
   - 变化量形如 $(t+u_j)-a_j$ 即 $t+(u_j-a_j)$，由于 $u_j - a_j$ 为前面处理过的正数，所以这里不可能出现负数变化量，只有可能变化量值求出来后 $\ge M$。
   - 而 $\ge M$ 的变化量是无意义的，我们要让其对 $M$ 取模（否则你绕一圈绕回来了没有绕的必要），并且只有在 $t \ge M - (u_j - a_j)$ 也就是 $(u_j - a_j) \ge M-t$ 的情况下是要取模的（这里的取模可以等价看作 $-M$），统计个数后乘法累加即可。

- $j$ 为偶数：
   - 变化量形如 $(u_j - t) - a_j$ 即 $(u_j - a_j) - t$，由于 $u_j - a_i$ 为前面处理过的 $< M$ 的值，所以这里不可能出现 $\ge M$ 的变化量，只有可能出现负数变化量。
   - 而负数变化量是需要 $+M$ 才合法的，并且只有在 $t > (u_j - a_j)$ 也就是 $(u_j - a_j) < t$ 的情况下是要 $+M$ 的，统计个数后乘法累加即可。

我们发现，两种情况归根到底都是根据 $(u_j - a_i)$ 的大小来判断的，而这些值最开始就固定了，不会变，因此直接把它们塞进数组，排序，要用到的时候二分查找即可。

然后基本上就结束了啦，记得开 `long long` 哦。

下面放的是赛时代码，有少许调试痕迹，底下还有思路注释，也许你也可以看看哦 qwq。

::::success[code && [submission](https://atcoder.jp/contests/abc467/submissions/77641050)]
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
const LL INF = 0x3f3f3f3f3f3f3f3f;
LL n,M,a[N],b[N],u[N],alsum,p1[N],p0[N],cnt1,cnt0,Ans;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}

int main(){
    n=read(),M=read();
    for(int i=1;i<=n;i++)a[i]=read();
    for(int i=1;i<n;i++)b[i]=read();
    u[1]=0;
    for(int i=2;i<=n;i++)
        u[i]=(b[i-1]-u[i-1]+M)%M;
    for(int i=1;i<=n;i++)
        if(i&1)p1[++cnt1]=(u[i]-a[i]+M)%M,alsum+=p1[cnt1];
        else p0[++cnt0]=(u[i]-a[i]+M)%M,alsum+=p0[cnt0];
    sort(p1+1,p1+cnt1+1);
    sort(p0+1,p0+cnt0+1);
    Ans=INF;
    for(int i=1;i<=n;i++){
        LL t=0;
        if(i&1)t=(a[i]-u[i]+M)%M;
        else t=(u[i]-a[i]+M)%M;
        //cout<<i<<":"<<t<<"!!\n";
        //t=0;
        LL res=alsum+(n%2)*t;
        int id=lower_bound(p1+1,p1+cnt1+1,M-t)-p1;
        res-=(cnt1-id+1ll)*M;
        id=lower_bound(p0+1,p0+cnt0+1,t)-p0-1;
        res+=(id+0ll)*M;
        //if(res==-3)cout<<"?\n";
        Ans=min(Ans,res);
    }
    cout<<Ans<<"\n";
    return 0;
}
/*
先让首位为 0 试试水
然后如果你增加首位的值
那么大致就是这样一个变化趋势图：
+ - + - + - + -
奇数 + 偶数 - 这个样子
那么你求值的时候就是看绝对值吧。啊不会要分类讨论吧。
不好做啊感觉

不是绝对值！是差值！啊啊啊我们有救了
你先让首位为 0 试水 得到每个位置的值
然后前面不是给提供了变化趋势吗
你就枚举每个 i（包括 1）然后求出变化到 a[i] 值的这个首位值
然后你求代价。这个代价怎么求呢？

假设最原始值为 x
首位为 0 时其值为 u
然后它是 + 的一个变化
现在你让首位为 t 了
那么它的累加量就是 t+u-x 这样子的
但是要对 M 取模（有可能变成 0）
这个取模好像并不是很好做
但是你考虑你 t 加到什么程度需要取模 取模就是减去一个 M 嘛。
那么你按从大到小存下这些 u-x 值
然后针对这个 t 计算有几个要取模的 减掉就行了

然后如果是 - 的变化呢？
累加量就是 u-t-x 吧 对
但是有可能要 +M
那你就根据这个 u-x 的大小
针对这个 t 计算有几个减炸了的
加上就行了

注意你存下来的 u-x 是 (u-x+M)%M 这个
+ 的情况下就是 t>=M-(u-x) 这样子
即 (u-x)>=M-t
- 的情况下就是 t>(u-x) 这样子
即 (u-x)<t
注意符号呀！然后基本上就结束了



*/
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc467_e [ABC467E] Adjacent Sums (hard)

- 作者：Muyangmiku（UID 933074）
- 发布时间：2026-07-19 11:23
- 点赞：19
- 原文链接：https://www.luogu.com.cn/article/lu44cdl6

我们先将题目形式化。
$$
\begin{cases}
a_1+a_2 \equiv b_1 \pmod{m}\\
a_2+a_3 \equiv b_2 \pmod{m}\\
\dots\\
a_{n-1}+a_n \equiv b_{n-1} \pmod{m}
\end{cases}
$$
做完本题的 Easy Version 后，我们发现其实只要确定了最终 $a_1$ 的值，后面的项模 $m$ 的余数都是可以确定的，因此我们考虑枚举最终 $a_1$ 为 $x$，将答案写成 $x$ 的函数。

$$
\begin{cases}
a_1 \equiv x \pmod{m}\\
a_2 \equiv b_1-a_1 \equiv b_1-x \pmod{m}\\
a_3 \equiv b_2-a_2 \equiv b_2-b_1+x \pmod{m}\\
\dots\\
a_n \equiv b_{n-1}-a_{n-1} \equiv b_{n-1}-b_{n-2}+b_{n-3}\dots - (-1)^n x\pmod{m}
\end{cases}
$$

不难发现，令 $c_i \equiv b_i-b_{i-1}+b_{i-2}-\dots$，是可以预处理出来的，因此最终的花费为：
$$f(x)=\sum_{i=1}^n ((c_i-(-1)^ix-a_i)\bmod m),x\in[0,m-1]$$
拆开奇偶来分析，并令 $d_i=(c_i-a_i) \bmod m$ 则：
$$f(x)=\sum_{i为奇数}((d_i+x)\bmod m)+\sum_{i为偶数}((d_i-x)\bmod m)$$
这样的函数就很经典了，因为 $d_i,x \in [0,m-1] $，令 $s=\sum_{i为奇数}(d_i+x)+\sum_{i为偶数}(d_i-x)$。

当 $d_i+x \geq m$ 时，相比 $s$ 会多减去一个 $m$；当 $d_i-x<0$ 时，相比 $s$ 会加上一个 $m$。

$s$ 本身是 $x$ 的一次函数，化简后 $s=\sum d_i +(n \bmod 2) x$。

因此，$f(x)$ 其实由很多分段的线段组成，这种函数的最值枚举断点分段即可，断点为 $m-d_i$ 和 $d_i+1$，注意线段的左端点可取而右端点不可取，每条线段又一定是单调不降的，我们要求最小值，也就只用考虑每个分段的左端点，即断点。

关于时间复杂度，每一项最多提供两个断点，而我们排了序，时间复杂度为 $O(n\log n)$。

### Code
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const int N=2e5+5;
int n,m;
ll a[N],b[N],c[N],d[N],f;
int main(){
    ios::sync_with_stdio(0);cin.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++) cin>>a[i];
    for(int i=1;i<n;i++) cin>>b[i];
    for(int i=1;i<=n;i++) c[i]=(b[i-1]-c[i-1]+m)%m,d[i]=(c[i]-a[i]+m)%m,f+=d[i];
    vector<ll> v,odd,even;//奇偶断点
    for(int i=1;i<=n;i++){
        if(i%2==0&&d[i]<m-1) v.push_back(d[i]+1),even.push_back(d[i]+1); //x在[0,m-1]，超过的直接不要了
        if(i%2==1&&d[i]>0) v.push_back(m-d[i]),odd.push_back(m-d[i]);
    } 
    sort(v.begin(),v.end());
    sort(even.begin(),even.end());
    sort(odd.begin(),odd.end());
    int i=0,j=0;
    ll ans=f;//实际上是f(0)
    for(ll x:v){
        while(i<odd.size()&&odd[i]<=x) i++;//奇数中，要多减去多少个m
        while(j<even.size()&&even[j]<=x) j++;//偶数中，要多加上多少个m
        ans=min(ans,f+x*(n%2)+(ll)m*(j-i));
    }
    cout<<ans;
    return 0;
}
/*g++ -O2 -std=c++17 test.cpp -o test && .\test< in.txt > out.txt*/
```

---

### 题解 3：题解：AT_abc467_e [ABC467E] Adjacent Sums (hard)

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-07-19 07:56
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/vi3fiweq

答案只与 $a_1$ 的增量 $\Delta$ 有关，记作 $f(\Delta)$。先计算出 $f(0)$ 的答案，以及 $0$ 的时候，每个数需要变成的数 $c_i$。

将答案写成 $\displaystyle f(\Delta)=\sum_{i=1}^n(c_i-a_i)+[c_i<a_i]m$。

$\Delta$ 增加 $1$ 的时候，所有 $i$ 为奇数的 $c$ 增加 $1$，所有偶数的 $c$ 减少 $1$。故而求和号前面部分的增量为某个大于等于 $0$ 的常数。所以突变点（使得某个 $c_i$ 从 $\geq a_i$ 与 $<a_i$ 产生转换的 $\Delta$）是必然不劣的。

你发现直接开个 $\rm map$ 维护 $D_d$ 表示当 $\Delta$ 从 $d-1$ 到 $d$ 的时候，$f$ 的额外增量是多少个 $m$ 就可以了（例如，对于 $i$ 是偶数且 $c_i>a_i$，那么其对 $D_{c_i-a_i+1}$ 有 $m$ 的贡献，对于 $i$ 是奇数且 $c_i<a_i$，那么其对 $D_{a_i-c_i}$ 有 $-m$ 的贡献）求的时候枚举有效增量进行累加。复杂度 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long
#define MAXN 200005
#define INF (int)1e18

int n,m,a[MAXN],b[MAXN],ned[MAXN],dif[MAXN];

inline void solve(){
	scanf("%lld%lld",&n,&m);
	for( int i = 1 ; i <= n ; i ++ ) scanf("%lld",&a[i]);
	for( int i = 1 ; i < n ; i ++ ) scanf("%lld",&b[i]);
	map<int,int> M;
	//维护模意义下需求，需求突变次数
	int now = a[1],ans = 0;
	for( int i = 2 ; i <= n ; i ++ ){
		ned[i] = ( b[i - 1] - now + m ) % m;
		ans += ( ned[i] >= a[i] ) ? ned[i] - a[i] : ned[i] - a[i] + m;
		now = ned[i];
	}
	for( int i = 2 ; i <= n ; i += 2 ){
		if( ned[i] >= a[i] ){
			M[ned[i] - a[i] + 1] += m;
		}
		else{
			if( ned[i] != a[i] - 1 ) M[m - ( a[i] - ned[i] ) + 1] += m;
		}
	}
	for( int i = 3 ; i <= n ; i += 2 ){
		if( ned[i] < a[i] ){
			M[a[i] - ned[i]] -= m;
		}
		else{
			if( ned[i] != a[i] ) M[m - ( ned[i] - a[i] )] -= m;
		}
	}
	//每个点的贡献是 ned[i] >= a[i] 时为 ned[i] - a[i]，否则为 m + ned[i] - a[i]
	//a[1] 增加 1 的时候，奇数位置都增加，偶数位置都减少，所以只用管那些突变 -m 或者 +m 的部分
	int S = ans,coef = n % 2;
	//a[1] 增加 1，S 增加 coef，然后增加若干 m 或减少若干 m，所以必然只用管突变的点
	//ned[i] 从 a[i] 变到 a[i] - 1，贡献突然增加 m；
	int num = 0;
	for( pair<int,int> p : M )
		num += p.second,ans = min( ans , S + p.first * coef + num );
	printf("%lld\n",ans);
}

signed main(){
	int t = 1;
	while( t -- ) solve();
	return 0;
}
```

---

### 题解 4：AT_abc467_e [ABC467E] Adjacent Sums (hard) 题解

- 作者：KobeBeanBryantCox（UID 865625）
- 发布时间：2026-07-20 22:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4xvje7en

# AT_abc467_e [ABC467E] Adjacent Sums (hard) 题解

**我没那么高的注意力，于是我数据结构代替大脑，暴力美学乱搞出来了。**

[题目传送门](https://www.luogu.com.cn/problem/AT_abc467_e)。

## 题意

操作任意多次，每次对一个 $A_i$ 增加 $1$，要求最终 $\forall i\in[1,n-1],(A_i+A_{i+1})\bmod m=B_i$。求最小操作次数。

## 思路

考虑类似[简单版](https://www.luogu.com.cn/problem/AT_abc467_c)的 dp。

设 $f_{i,j}$ 表示到 $i$ 这个位置，上一个位置操作了 $j$ 次的最小操作次数。

考虑转移，朴素的方法是枚举上一个位置操作了多少次，这一次操作的次数是确定的。

观察，假设 $m=10$：

- 初始 $f_2$：`0 1 2 3 4 5 6 7 8 9`。

- 假设如果 $A_1$ 不操作，那么要操作 $A_2$ 五次才满足 $A_1+A_2=B_1$。

- 操作次数：`5 4 3 2 1 0 9 8 7 6`。

- ~~此时这个操作次数正是下一次的 dp 下标，因此后文提到需要区间翻转。~~

- 故 $f_3$：`5 5 5 5 5 5 15 15 15 15`。

考虑 $f_3$ 怎么来的：**对 $f_2$ 区间加等差数列再区间翻转。**

然后直接上文艺平衡树就做完了。时间复杂度 $O(n\log n)$。

## AC 代码

极为难写。如果不会写值域大的平衡树可以参考以下代码。

这份代码直接提交 c 题是可以过的。

```cpp
#include<bits/stdc++.h>
#define Code using
#define by namespace
#define wjb std
Code by wjb;
#define int long long
int in()
{
	int k=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9')
	{
		if(c=='-')f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
	return k*f;
}
void out(int x)
{
	if(x<0)putchar('-'),x=-x;
	if(x>9)out(x/10);
	putchar(x%10+'0');
}
const int N=1e6+10;
int ans=1e18;
struct fhq_treap
{
	struct node
	{
		int len,st,d,tagst,tagd;
		int lc,rc,siz,rnk;
		bool rev;
	}tr[N];
	#define lc(x) tr[x].lc
	#define rc(x) tr[x].rc
	int rt=0,cnt=0;
	void pushup(int x){tr[x].siz=tr[x].len+tr[lc(x)].siz+tr[rc(x)].siz;}
	int newnode(int len,int st,int d)
	{
		tr[++cnt]={len,st,d,0,0,0,0,len,rand(),0};
		return cnt;
	}
	void setadd(int x,int st,int d)
	{
		if(!x)return;
		if(tr[x].rev)st+=(tr[x].siz-1)*d,d=-d;
		tr[x].st+=st+tr[lc(x)].siz*d,tr[x].d+=d;
		tr[x].tagst+=st,tr[x].tagd+=d;
	}
	void setrev(int x)
	{
		if(!x)return;
		tr[x].rev^=1;
	}
	void pushdown(int x)
	{
		if(!x)return;
		int st=tr[x].tagst,d=tr[x].tagd;
		setadd(lc(x),st,d);
		setadd(rc(x),st+(tr[lc(x)].siz+tr[x].len)*d,d);
		tr[x].tagd=tr[x].tagst=0;
		if(tr[x].rev)
		{
			swap(lc(x),rc(x)),setrev(lc(x)),setrev(rc(x));
			tr[x].st+=(tr[x].len-1)*tr[x].d;
			tr[x].d=-tr[x].d;
			tr[x].rev=0;
		}
	}
	void split(int p,int &x,int &y,int k)
	{
		if(!p)return x=y=0,void();
		pushdown(p);
		int ls=tr[lc(p)].siz,len=tr[p].len;
		if(k<=ls)split(lc(p),x,lc(p),k),y=p,pushup(y);
		else if(k>=ls+len)split(rc(p),rc(p),y,k-ls-len),x=p,pushup(x);
		else
		{
			int llen=k-ls,rlen=len-llen,ll=0,rr=0;
			if(llen>0)
			{
				ll=newnode(llen,tr[p].st,tr[p].d);
				lc(ll)=lc(p),pushup(ll);
			}
			else ll=lc(p);
			if(rlen>0)
			{
				rr=newnode(rlen,tr[p].st+llen*tr[p].d,tr[p].d);
				rc(rr)=rc(p),pushup(rr);
			}
			else rr=rc(p);
			x=ll,y=rr;
		}
	}
	int merge(int x,int y)
	{
		if(!x||!y)return x|y;
		if(tr[x].rnk<tr[y].rnk)
		{
			pushdown(x),rc(x)=merge(rc(x),y);
			pushup(x);return x;
		}
		else
		{
			pushdown(y),lc(y)=merge(x,lc(y));
			pushup(y);return y;
		}
	}
	void modify(int l,int r,int st,int d)
	{
		if(l>r)return;
		int x,y,z;split(rt,x,y,l),split(y,y,z,r-l+1);
		setadd(y,st,d),rt=merge(x,merge(y,z));
	}
	void reverse(int l,int r)
	{
		if(l>r)return;
		int x,y,z;split(rt,x,y,l),split(y,y,z,r-l+1);
		setrev(y),rt=merge(x,merge(y,z));
	}
	void dfs(int u)
	{
		if(!u)return;
		pushdown(u);
		int v=(tr[u].d>=0?tr[u].st:tr[u].st+(tr[u].len-1)*tr[u].d);
		ans=min(ans,v),dfs(lc(u)),dfs(rc(u));
	}
}T;
int n,m,a[N],b[N];
signed main()
{
	n=in(),m=in();
	for(int i=1;i<=n;i++)a[i]=in();
	for(int i=2;i<=n;i++)b[i]=in();
	T.rt=T.newnode(m,0,1);
	for(int i=2;i<=n;i++)
	{
		int p=b[i]-(a[i-1]+a[i])%m;
		if(p<0)p+=m;
		T.modify(0,p,p,-1),T.modify(p+1,m-1,m-1,-1);
		T.reverse(0,p),T.reverse(p+1,m-1);
	}
	T.dfs(T.rt),out(ans);
	return 0;
}
```

---

### 题解 5：题解：AT_abc467_e [ABC467E] Adjacent Sums (hard)

- 作者：Shellchen（UID 935896）
- 发布时间：2026-07-19 21:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9l0ljp11

有点神秘的题目。

我们令 $C_i=B_i-A_i-A_{i+1}$。那么操作就变成：选择一个 $i$，令 $C_i \gets C_i-1$，$C_{i+1} \gets C_{i+1}-1$，或者单独令 $C_1 \gets C_1-1$，或者单独令 $C_{N-1} \gets C_{N-1}-1$。目标就变成令所有 $C_i \equiv 0 \pmod M$。

下面我们记操作 $C_1$ 为操作 $0$，操作 $C_{N-1}$ 为操作 $N-1$，操作 $C_i,C_{i+1}$ 为操作 $i$。

先假设操作 $0$ 进行 $0$ 次。那么操作 $1$ 就要进行 $C_1$ 次，因为这样才能把 $C_1$ 完成。操作 $2$ 就要进行 $(C_2-C_1) \bmod M$ 次（注意是数学意义上的取模，如 $-3 \equiv 1 \pmod 4$）。以此类推可以求出所有的操作次数。

接下来，考虑如果额外进行一次操作 $0$，会有什么影响？

操作 $1$ 可以少做一次，因为操作 $0$ 已经动了一下 $C_1$ 了。操作 $2$ 要多做一次因为操作 $1$ 少动了 $C_2$ 一次。以此类推，奇数编号的操作可以少做一次，偶数编号的可以多做一次。

所以，如果 $N$ 是奇数，操作 $0$ 多一次的话总共就要多进行一次，否则不会额外增加。

但是还有一种特殊情况。假设操作 $i$ 需要做 $k$ 次，并且 $i$ 是奇数，那么如果操作 $0$ 的次数超过 $k$，它的操作次数就会负掉，也就是说会多出 $M$ 次操作。

同理，假设操作 $i$ 需要做 $k$ 次，并且 $i$ 是偶数，那么如果操作 $0$ 的次数超过 $M-1-k$，它的操作次数就会超过 $M$，也就是说会少 $M$ 次操作。

很明显，选择操作次数有这种特殊变化的时候才是最优的。所以枚举计算即可。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ui unsigned int
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&(-(x)))
#define popc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#define double long double
#define sqrt(x) sqrtl(x)
#define cbrt(x) cbrtl(x)
#define pow(x,y) powl(x,y)
#define sin(x) sinl(x)
#define cos(x) cosl(x)
#define tan(x) tanl(x)
#define vct basic_string
const int N=5e5+10,mod=998244353;
int a[N],b[N],c[N];
pii p[N];
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>a[i];
	for(int i=1;i<n;i++) cin>>b[i];
	for(int i=1;i<n;i++) c[i]=(m-a[i]-a[i+1]+b[i]+m)%m;
	int lp=c[1];
	p[1].fi=c[1]+1,p[1].se=m;
	int ts=c[1];
	for(int i=2;i<n;i++)
	{
		int t=(c[i]-lp+m)%m;
		if(i&1) p[i].fi=t+1,p[i].se=m;
		else p[i].fi=m-t,p[i].se=-m;
		ts+=t;
		lp=t;
	}
	sort(p+1,p+n);
	int ans=ts,s=0;
	for(int i=1;i<n;i++)
	{
		s+=p[i].se;
		if(p[i+1].fi==p[i].fi) continue;
		ans=min(ans,s+ts+p[i].fi*(n&1));
	}
	cout<<ans;
	return 0;
}
```
:::

---

### 题解 6：题解：AT_abc467_e [ABC467E] Adjacent Sums (hard)

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-07-19 13:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/t4tbmfy8

## 题意简述
给定序列 $\{a_n\}$ 和 $\{b_{n-1}\}$，求满足 $(a_i + d_i + a_{i+1} + d_{i+1}) \equiv b_i \pmod m$ 的序列 $\{d_n\}$ 的每一项的和的最小值。

## 思路
先设 $b'_i = (b_i - a_i - a_{i+1}) \bmod m$，则 $\{d_n\}$ 满足条件等价于 $d_i + d_{i+1} = b'_i$。设 $d_1 = x$，则 $d_k = (b'_{k-1} - d_{k-1}) \bmod m$。以此类推，$d_k = (\sum_{i=1}^{k-1} (-1)^{k-1-i} b'_i + (-1)^{k+1} x) \bmod m$。

令 $c_k = \sum_{i=1}^{k-1} (-1)^{k-1-i} b'_i$，对于 $k = 2m + 1$，$a_k$ 增加 $(c_k + x) \bmod m$，值在 $x \in [0,M-c_k)$ 时为 $c_k + x$，在 $[M-c_k,M)$ 时为 $c_k + x - M$；对于 $k = 2m$，$a_k$ 增加 $(c_k - x) \bmod m$，值在 $x \in [0,c_k]$ 时为 $c_k - x$，在 $x \in (c_k,M)$ 时为 $c_k + M - x$。

于是我们可以用 $k = 2m + 1$ 时的 $M - c_k$ 来分割 $x$，$k = 2m$ 时的 $c_k + 1$ 来分割 $x \in [0,M)$ 为一个个左闭右开区间。显然系数为 $[2 \nmid n]$ 恒大于等于 $0$，一段区间内取最小点计算即可。

至于区间增加常数可以先排序离散化所有区间再用差分解决。由于段数最多 $O(n)$，排序一下 $O(n \log n)$，$c_k =( b'_{k-1} - c_{k-1}) \bmod m$ 可以在 $O(n)$ 内计算，总时间复杂度 $O(n \log n)$，空间复杂度 $O(n)$。

## 代码
细节比较多
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
int n, k;
ll m;
ll a[200007];
ll b[200007];
ll c[200007];
ll pos[200007]; // 分割点
ll inc[200007]; // 常数
ll ans = 0x3f3f3f3f3f3f3f3f;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> m;
  for (int i = 1; i <= n; i++)
    cin >> a[i];
  for (int i = 1; i < n; i++)
    cin >> b[i];
  for (int i = 1; i <= n; i++) {
    b[i] = (b[i] + (m << 1) - a[i] - a[i + 1]) % m;
    c[i] = (b[i - 1] + m - c[i - 1]) % m;
    if (i & 1)
      pos[i] = m - c[i];
    else
      pos[i] = c[i] + 1;
  }
  pos[n + 1] = m;
  sort(pos + 1, pos + n + 2);
  k = unique(pos + 1, pos + n + 2) - pos - 1; // 离散化
  for (int i = 1, j; i <= n; i++) {
    if (i & 1) {
      j = lower_bound(pos + 1, pos + k + 1, m - c[i]) - pos;
      inc[1] += c[i];
      inc[j + 1] -= m;
    } else {
      j = lower_bound(pos + 1, pos + k + 1, c[i] + 1) - pos;
      inc[1] += c[i];
      inc[j + 1] += m;
    }
  }
  for (int i = 1; i <= k; i++) {
    inc[i] += inc[i - 1];
    ans = min(ans, (n & 1) * pos[i - 1] + inc[i]);
  } // 左闭右开区间起点
  cout << ans << '\n';
}
```

---

### 题解 7：题解：AT_abc467_e [ABC467E] Adjacent Sums (hard)

- 作者：ShanLing（UID 566353）
- 发布时间：2026-07-22 20:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bvimhi9w

分享一种神秘~~且麻烦~~的做法。

首先随意地构造一组 $c_1,c_2,\dots ,c_n$，使得 $c_i+c_{i+1}=b_i$。一种简单的构造方法是令 $c_1=0$，后面的多退少补。

然后因为 $a_i+a_{i+1} \equiv b_i \Leftrightarrow a_i+a_{i+1}-b_i \equiv 0 \Leftrightarrow (a_i-c_i)+(a_{i+1}-c_{i+1}) \equiv 0$，所以题目条件就可以看成给 $a_i+c_i$ 加上总和最小数，使得相邻两项的和能被 $M$ 整除。下文所述的 $a_i$ 即为 $a_i+c_i$。

发现最终的序列取模后一定是形如 $x,m-x,x,m-x,x,\dots$ 的，所以如果钦定 $a_1$ 最后的值（设其为 $v$），就能把整个序列还原。

现在考虑如何快速对于一个 $v$ 算出答案。先把奇数项和偶数项分开，则奇数项都要变成 $v$，偶数项都要变成 $m-v$。只保留奇数项，那么小于等于 $v$ 的 $a_i$ 需要变成 $v$，大于 $v$ 的 $a_i$ 需要变成 $m+v$。将 $a$ 排序后找到最后一个小于等于 $v$ 的项 $a_k$，再设奇数项共有 $h$ 个，那么总代价就是 $h\times v+(h-k)\times m-\sum a_i$。二分找到 $k$，然后直接计算即可。偶数项同理。

但是 $v$ 的可能取值是 $10^9$ 级别的，无法一个个枚举。通过上面的式子容易发现一个能取到最小值的 $v$ 必然等于 $0$，或某个 $a_i$（奇数项）或 $m-a_i$（偶数项），因为如果 $v$ 在两个上述值之间，将其减一后含 $m$ 的项不会变（$k$ 不变），而含 $v$ 的项不变（奇偶的 $h$ 相等）或变小 （奇项的 $h$ 多一）。

最终的做法就是拿 $v$ 的每个可能取值试一试，求最小值。需要注意的是 $v=m$ 的答案需要特判，因为此时 $a_i=0$ 的项不用变化。然后要开 long long。

代码实现的时候把二分换成了双指针。
```
#include <bits/stdc++.h>
using namespace std;
const int N=2e5+5;
#define int long long

int n,m,a[N],b[N*2],f[N*2];
vector<int> c;

void solve1()
{
    for(int i=1;i<=n;i+=2)
        c.push_back(a[i]);
    sort(c.begin(),c.end());
    auto it=c.begin();
    for(int i=1;i<=n;i++)
    {
        while(it!=c.end()&&*it<=b[i])
            it++;//双指针找到 k
        f[i]=1ll*(c.end()-it)*m+1ll*(n+1)/2*b[i];
    }
}

void solve2()
{
    c.clear();
    for(int i=2;i<=n;i+=2)
        c.push_back(a[i]);
    sort(c.begin(),c.end());
    auto it=c.begin();
    for(int i=n;i>=1;i--)
    {
        b[i]=m-b[i];//偶数项的 v 实际是 m-v
        while(it!=c.end()&&*it<=b[i])
            it++;
        f[i]+=1ll*(c.end()-it)*m+1ll*n/2*b[i];
    }
}

signed main()
{
    scanf("%lld%lld",&n,&m);
    for(int i=1;i<=n;i++)
        scanf("%lld",&a[i]);
    for(int i=2;i<=n;i++)
    {
        scanf("%lld",&b[i]);
        (b[i]-=b[i-1])%=m;
        (a[i]+=m-b[i])%=m;//将 a[i] 变成 a[i]-c[i]
    }
    for(int i=1;i<=n;i+=2)
        b[i]=a[i];
    for(int i=2;i<=n;i+=2)
        b[i]=m-a[i];
    sort(b+1,b+n+1);
    solve1();//计算奇数项
    solve2();//计算偶数项
    int sum=0,ans=0;
    for(int i=1;i<=n;i++)
    {
        sum+=a[i];
        if(a[i])
            ans+=m-a[i];
    }//特判 v==n
    for(int i=1;i<=n;i++)
        ans=min(ans,f[i]-sum);
    printf("%lld",ans);
    return 0;
}
```

---

### 题解 8：题解：AT_abc467_e [ABC467E] Adjacent Sums (hard)

- 作者：LewisCarroll（UID 797647）
- 发布时间：2026-07-19 18:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/47x4ffoe

[更好的体验](https://www.cnblogs.com/Johnny904903/p/21635679)

题意：

- 给长度为 $n$ 与 $n-1$ 的序列 $A$ 和 $B$，所有元素都在 $[0,M-1]$ 内。
- 一次操作：将 $A_i$ 增加 $1$。
- 目标：满足 $(A_i + A_{i+1}) \bmod M = B_i$。
- 求最少操作次数。

---

设最终数组为 $x$，则满足 $x_i+x_{i+1}\bmod M=B_i$。可以发现 $x_1$ 确定则整个序列 $x$ 确定。

$$x_2 \equiv B_1-x_1 \pmod M$$
$$x_3 \equiv B_2-x_2 \equiv B_2-B_1+x_1\pmod M$$
$$\dots$$
$$x_n \equiv B_n-B_{n-1}+B_{n-2}-\dots +(-1)^{n+1}B_1+x_1\pmod M$$

所以设 $s_1=0$，$s_{i+1}=(B_i-s_i)\bmod M$（其实这里 $s$ 就是一个满足条件的 $x$），$x_i=(s_i+(-1)^{i+1}x_1)\bmod M$。

让 $A_i$ 到达 $x_i$ 的最小步数为 $(x_i-A_i)\bmod M$。

我们想求 $f(x_1)=\sum_{i=1}^{n}(x_i-A_i)\bmod M$ 的最小值，设 $v_i=(s_i-A_i)\bmod M$。

考察第 $i$ 项，当 $i$ 是奇数是 $(v_i+x_1)\bmod M$，反之为 $(v_i-x_1)\bmod M$。

$i$ 为奇时 $v_i+x_1-M*[x_1\ge M-v_i]$，反之为 $v_i-x_1+M*[x1\ge v_i+1]$。

$f$ 就是一个分段函数，那最小值一定是在每一段的分界上，用 $\rm map$ 记录每个临界点计算 $x_1$ 在这个区间的 $f(x_1)$，开头 $1$ 结尾 $M$ 也计算一遍，取最小。

复杂度 $O(n\log n)$。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define dwn(i,a,b) for(int i=(a);i>=(b);i--)
const int N=200005;
#define int long long
int a[N],b[N],s[N],v[N],n,m;
map<int,int>mp;
signed main()
{
	cin>>n>>m;
	rep(i,1,n) cin>>a[i];
	rep(i,1,n-1) cin>>b[i];
	rep(i,2,n)
	{
		s[i]=(b[i-1]-s[i-1])%m;
		if(s[i]<0) s[i]+=m;
	}
	int cnt=0,c0=0;
	rep(i,1,n)
	{
		v[i]=(s[i]-a[i])%m;
		if(v[i]<0) v[i]+=m;
		cnt+=v[i];
		if(i&1) ++c0;
		else --c0;
	}
	rep(i,1,n)
		if(i&1)
		{
			int x=(m-1-v[i])%m;
			if(x<=m-2) mp[x]-=m;
		}else if(v[i]<=m-2) mp[v[i]]+=m;
	int ans=cnt,tot=0;
	for(auto&p:mp) tot+=p.second;
	ans=min(ans,cnt+c0*(m-1)+tot);
	int ls=0;
	for(auto&p:mp)
	{
		ls+=p.second;
		ans=min(ans,cnt+c0*(p.first+1)+ls);
	}
	cout<<ans<<'\n';
}
```

---

### 题解 9：题解：AT_abc467_e [ABC467E] Adjacent Sums (hard)

- 作者：wing_heart（UID 542128）
- 发布时间：2026-07-19 15:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u2gtpjpm

## 题意

给定 $n,m$。给你长度为 $n$ 的序列 $\{a_i\}$ 和长度为 $n-1$ 的序列 $\{b_i\}$。

你可以进行任意次操作：将任意 $a_i$ 加 $1$。

问最小操作次数，使得 $\forall i\in[1,n-1], a_i+a_{i+1} \equiv b_i \pmod{m}$。

$n \le 2\times 10^5,m \le 10^9$。

## 思路

令长度为 $n-1$ 的序列 $d_i = (b_i - (a_i+a_{i+1})) \bmod m$。

令序列 $\{c_i\}$ 表示 $a_i$ 加了 $c_i$。

题目限制即为 $c_i+c_{i+1} \equiv d_i \pmod{m}$。

先令 $c_1=t$，然后从前往后依次给 $c$ 赋值。

$c_2 = d_1-t\\c_3 = d_2-d_1+t\\c_4 = d_3-d_2+d_1-t\\\cdots$

（全部是模 $m$ 意义下的）

所以我们令 $f_i = (\sum_{x=1}^{i-1} (-1)^{[x \equiv i \pmod{2}]}d_x) \bmod m$。即 $c_i = f_i+t$。

发现很难直接找出最合适的 $t$，不妨一个个试。只有 $O(n)$ 个 $t$ 会使得某些 $c_i$（或者说 $f_i$）减到 $0$ 或者加到 $m$，使得结果不太规律。

所以找出这些特殊的 $t$，从小到大枚举即可。（显然没有涉及到加减 $m$ 的时候，较小的 $t$ 不会更劣：$2\mid n$ 时不变，$2\nmid n$ 时更优）

时间复杂度 $O(n\log n)$。

## code

有一点细节。

```cpp
#include<bits/stdc++.h>
#define sf scanf
#define pf printf
#define rep(x,y,z) for(int x=y;x<=z;x++)
#define per(x,y,z) for(int x=y;x>=z;x--)
using namespace std;
typedef long long ll;
namespace wing_heart {
	const int N=2e5+7;
	const ll inf=0x3f3f3f3f3f3f3f3f;
	int n,m;
	int a[N],b[N],d[N],f[N],t[N],id[N];
	ll s,ans;
	bool cmp(int x,int y) {
		return t[x]<t[y];
	}
    void main() {
		sf("%d%d",&n,&m);
		rep(i,1,n) sf("%d",&a[i]);
		rep(i,1,n-1) sf("%d",&b[i]);
		rep(i,1,n-1) d[i] = ((b[i]-a[i]-a[i+1])%m+m)%m;
		rep(i,2,n) f[i] = (-f[i-1] + d[i-1]+m)%m, s+=f[i], t[i] = i&1 ? m-f[i] : f[i];
		t[1]=m;
		ans = s;
		rep(i,1,n) id[i]=i;
		sort(id+1,id+n+1,cmp);
		int cnt=0;
		rep(i,1,n) {
			int p = id[i];
			if(t[p]==m) break;
			if(!t[p]) {
				s+=m;
				continue;
			}
			if(p&1) s-=m;
			else cnt++;
			if(t[id[i+1]]!=t[p]) ans = min(ans,s+(n&1 ? t[p] : 0)), s+=1ll*m*cnt, cnt=0;
		}
		pf("%lld\n",ans);
    }
}
int main() {
    #ifdef LOCAL
    freopen("in.txt","r",stdin);
    freopen("my.out","w",stdout);
    #endif
    wing_heart :: main();
}
```

---

### 题解 10：题解：AT_abc467_e [ABC467E] Adjacent Sums (hard)

- 作者：David_H_（UID 238981）
- 发布时间：2026-07-19 09:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vz7r9u28

我不是很喜欢这道题。

## 题意

给定取值在 $0$ 到 $m-1$ 的两个数列 $A=(a_i)$ 和 $B=(b_i)$，$A$ 的长度为 $n$，$B$ 的长度为 $n-1$。你可以进行下面的操作任意次：
 - 选定 $A$ 中的某个元素，给他加 $1$。

求使得 $a_i+a_{i+1}\equiv b_i\pmod m$ 对 $i=1,2,\dots, n-1$ 成立的最小操作次数。

其中，$n\leq 2\times 10^5, m\leq 10^9$。

## 思路

下面取模结果都在自然数范围内。

简单转化。令 $b_i\gets b_i-a_i-a_{i+1}\mod m$。问题转化为如果 $D=(d_i)$ 满足 $d_i+d_{i+1}\equiv b_i\pmod m$，求 $S:=\sum_{i=1}^n d_i$ 的最小值。显然有 $d_i<m$。

一个朴素想法是去枚举 $d_1$ 所有可能的取值，但是这样时间复杂度就是 $O(nm)$ 了爆炸了。然后简单思考发现其实根本不用枚举 $m$ 个取值，因为有很多取值它的结果都是相同的（或者加 1 之后是至少不降的，详细原因看下文，这样答案肯定比跳跃点要劣）。因此我们去枚举跳跃 $m$ 的点，然后思考值会变化多少就好。

如果令 $d_1=t$ 确定后，$d_2=(b_1-t)\bmod m$，$d_3=(b_2-(b_1-t))\bmod m=(t+(b_2-b_1))\bmod m$，以此类推，发现 $d_i$ 取值具有 $(k-t)\bmod m$ 或者 $(t+k)\bmod m$ 的形式。这表明加 $1$ 之后如果没有发生跳跃，那么 $S$ 的改变是 $n\bmod 2$。两者的跳变分别发生于 $k\to k+1$ 和 $m-1-k\to m-k$。所以我们把所有这样的点拉进来，然后维护改变的值和累计跳变的数就好了。

时间复杂度为 $O(n\log n)$，瓶颈在排序。

## Code

人生苦短，我用 python。python 的一个特性就是取模都放在自然数里面。

```py
import sys
from collections import defaultdict, deque, Counter
from itertools import accumulate, permutations, combinations
from heapq import heappush, heappop, heapify
from bisect import bisect_left, bisect_right
from functools import lru_cache
from copy import deepcopy

sys.setrecursionlimit(2000000)

input = sys.stdin.readline

n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))


for i in range(n - 1):
    b[i] = (b[i] - a[i] - a[i + 1]) % m

# print(b)
c = []

ans = 0
cur = 0

sgn = n % 2

for i in range(n):
    k = cur % m
    ans += k
    c.append((m - k, -m) if i % 2 == 0 else (k + 1, m))
    if i < n - 1:
        cur = b[i] - cur

c.sort()
i = 0
val = ans
prev = 0

while i < len(c):
    pos = c[i][0]
    j = 0
    while i < len(c) and c[i][0] == pos:
        j += c[i][1]
        i += 1
    val += sgn * (pos - prev) + j
    ans = min(ans, val)
    prev = pos

print(ans)
```

---

