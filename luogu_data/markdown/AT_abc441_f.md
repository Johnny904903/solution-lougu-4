# AT_abc441_f [ABC441F] Must Buy

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 背包 DP, bitset
- 提供者：洛谷
- 时间限制：2500 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc441_f

## 题目描述

一家商店出售 $N$ 件商品，编号分别为商品 $1$、商品 $2$、$\ldots$、商品 $N$。  

第 $i$ 件 $(1\leq i\leq N)$ 商品的价格为 $P_i$ 日元，价值为 $V_i$。该商店每种商品只有一件存货。

高桥想选择一些商品，使总价最多为 $M$ 日元。  

在这里，可以保证 $M$ 至少是任何一件商品的价格。也就是说，对于任意 $1\leq i\leq N$，都存在一种方法来选择商品，使得总价最多为 $M$ 日元，并且包含商品 $i$。

对于每个 $1\leq i\leq N$，确定商品 $i$ 属于以下三类中的哪一类：

- A 类：为了使所选商品的总价值最大（同时使总价不超过 $M$ 日元），必须选择该商品。
- B 类：为了使所选商品的总价值最大（同时使总价不超过 $M$ 日元），可以选择该商品，也可以不选择该商品。
- C 类：要使所选商品的总价值最大（同时使总价不超过 $M$ 日元），则绝对不能选择该商品。

## 输入格式

输入内容按如下格式给出：

>$N$ $M\\$
$P_1$ $V_1\\$
$P_2$ $V_2\\$
$\vdots\\$
$P_N$ $V_N\\$

## 输出格式

打印由 `A`、`B` 和 `C` 组成的长度为 $N$ 的字符串。

如果商品 $i$ $(1\leq i\leq N)$ 属于类别 $X$（其中 $X$ 是 `A`、`B` 或 `C`），则输出字符串的第 $i$ 个字符应为 $X$。

## 样例

### 样例输入 #1

```text
5 7
2 5
2 5
3 5
3 10
3 20
```

### 样例输出 #1

```text
BBCBA
```

### 样例输入 #2

```text
7 3
1 1
1 1
1 2
1 2
1 2
1 3
1 3
```

### 样例输出 #2

```text
CCBBBAA
```

## 提示

### 样例 $1$ 解释

在选择商品时，如果总价最多为 $7$ 日元，则可能的最大总价值为 $30$ 日元，可以通过以下方法之一实现：

- 选择商品 $1$、$2$ 和 $5$。
- 选择商品 $4$ 和 $5$。

(没有其他方法可以选择商品，使总价最多为 $7$ 日元，总价值为 $30$ 日元）。  

因此，每个商品的类别如下：

- 商品 $5$ 是为了使所选商品的总价值最大而必须选择的商品（A 类）。
- 商品 $1$、$2$ 和 $4$ 是为了使所选商品的总价值最大而可能选择或不选择的商品（B 类）。
- 商品 $3$ 是一个绝对不可能被选中来最大化所选商品总价值的商品（C 类）。

因此，根据输出格式，打印 `BBCBA`。

### 样例 $2$ 解释

从商品 $3$、$4$、$5$ 中任选一项，并选择商品 $6$ 和 $7$，使得总价值最大。  

请注意，即使两个商品的价格和价值均相同，它们仍会被区分为不同的商品。

### 数据规模与约定

对于 $100\%$ 的数据:

- $1\leq N\leq 1000$
- $1\leq M\leq 5\times 10^4$
- $1\leq P_i\leq M$
- $1\leq V_i\leq 10^9$
- 所有输入值均为整数。

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：AT_abc441_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-01-18 21:22
- 点赞：20
- 原文链接：https://www.luogu.com.cn/article/78xeblvc

场 F。开心喵。

蓝 Perf。开心喵。

$+53$。开心喵。

完了怎么是历史纪念日 /jk，这怎么是我第一次 ABCDEF 啊 /cy！

高兴之余也得感叹自己太菜了。

菜得不成样子了都。

---

观察题目，转化题意，考虑对每个物品 $i$ 求出两类背包结果：第一类是强制包含物品 $i$，即必须得选物品 $i$ 的；第二类是强制不包含物品 $i$，也就是一定不得选物品 $i$ 的。设这两个的值分别为 $S$ 和 $T$。

令全局最优价值为 $V$，则我们可以得出结论：

- `A` 类：$S = V$ 且 $T < V$。
- `B` 类：$S = V$ 且 $T = V$。
- `C` 类：$S < V$。

全局最优价值是简单的，跑一次 DP 就可以做出来，但是我们没法根据每个 $i$ 都单独跑一次 DP 分别求出 $S$ 和 $T$ 啊！$O(n^2 m)$ 会炸。

我们需要选择更加优秀的办法。

注意到强制包含与不包含物品 $i$ 其实可以拆成三段：$[1,i-1]$ 和 $[i+1,n]$，以及 $i$。

$i$ 是简单的，不用多说；然后你又能注意到，$[1,i-1]$ 和 $[i+1,n]$ 分别是物品前后缀，DP 状态定义一直都有“当前考虑了前 $i$ 个物品……”这一栏，于是我们就可以正着跑一次 DP 再反着跑一次 DP 然后取对应的前后缀解决这个问题了！

于是我们只需要枚举前缀代价 $x$，那么后缀代价就是 $m-x$（强制不选 $i$）或者 $m - a_i - x$（强制选 $i$，其中 $a_i$ 是选 $i$ 的代价）。对应找就行了，记得强制选 $i$ 的时候最后还要加上 $i$ 的价值 $val_i$。

这样我们就能够 $O(nm)$ 预处理再 $O(m)$ 得到一个物品 $i$ 对应的 $S$ 和 $T$ 值啦！这样就可以快速判断到底是哪一类物品了。

于是最终我们就能够得到一个时间复杂度 $O(nm)$ 的算法了，在该题的数据范围下完全没有问题啦。可能有个 $3$ 的常数 /kel，但是问题不大。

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
using namespace std;
const int N = 1005;
const int M = 5e4+5;
LL n,m,a[N],val[N];
LL dps[N][M],dpt[N][M],MXval;
char ans[N];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}

int main(){
    n=read(),m=read();
    for(int i=1;i<=n;i++)a[i]=read(),val[i]=read();
    for(int i=1;i<=n;i++)
        for(int j=0;j<=m;j++){
            dps[i][j]=dps[i-1][j];
            if(j>=a[i])dps[i][j]=max(dps[i][j],dps[i-1][j-a[i]]+val[i]);
        }
    for(int i=n;i>=1;i--)
        for(int j=0;j<=m;j++){
            dpt[i][j]=dpt[i+1][j];
            if(j>=a[i])dpt[i][j]=max(dpt[i][j],dpt[i+1][j-a[i]]+val[i]);
        }
    MXval=dps[n][m];
    for(int i=1;i<=n;i++){
        LL Myes=0,Mno=0;
        for(int x=0;x<=m;x++)
            Mno=max(Mno,dps[i-1][x]+dpt[i+1][m-x]);
        for(int x=0;x<=m-a[i];x++)
            Myes=max(Myes,val[i]+dps[i-1][x]+dpt[i+1][m-a[i]-x]);
        if(Myes<MXval)ans[i]='C';
        else if(Mno<MXval)ans[i]='A';
        else ans[i]='B';
    }for(int i=1;i<=n;i++)cout<<ans[i];cout<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：我的bitset不会输！！！

- 作者：SunsetVoice（UID 659460）
- 发布时间：2026-01-19 21:55
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/wfn7um7m

这个题，对，可以 `bitset`。

为什么呢，你考虑你的每一次转移暴力合并：

- 更新大于不更新，即必须选，直接从选的转移过来加上第 $i$ 个物品。
- 更新等于不更新，即可以选，这时候必选要与，可选要或。

最后既不是必选也不是可选的就是必不选的。然后这个东西是 $O(n^2m)$ 的，那这四倍空间，还只有与和或，直接一手 `bitset` 就做完了。

复杂度 $O(\frac{n^2m}{w})$，其中一般情况下 $w=64$。[场上最大点刚好一秒左右](https://atcoder.jp/contests/abc441/submissions/72551807)，然后就是，记得最后要取取不满的情况的 `bitset` 的交或者并。

---

### 题解 3：题解：AT_abc441_f [ABC441F] Must Buy

- 作者：tuntunQwQ（UID 1360328）
- 发布时间：2026-01-19 14:15
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/1spwxw10

前后缀背包模板题。

正着反着各跑一遍 01 背包，记为 $dp1$ 和 $dp2$。

枚举每一个 $i$，分别求出选或不选 $i$ 的最大价值。

不选 $i$，我们可以枚举前 $i-1$ 个的体积为 $j$，价值为 $dp1_{i-1,j}+\max_{k=0}^{M-j}{dp2_{i+1,k}}$。

我们可以记录 $dp2$ 的前缀最大值，$O(1)$ 求出 $\max_{k=0}^{M-j}{dp2_{i+1,k}}$。

选 $i$，就相当于总容量减去 $P_i$，总价值加上 $V_i$，然后求一遍不选 $i$ 的价值。

然后把选 $i$ 和不选 $i$ 的价值与全局最优解比较即可，时间复杂度 $O(NM)$。

代码如下，可供参考：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e3+10,M=5e4+10;
typedef long long ll;
int n,m,p[N],v[N];ll ans,dp1[N][M],dp2[N][M];
char c[N];
int main() {
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++){
    	cin>>p[i]>>v[i];
	}
    for(int i=1;i<=n;i++){
    	for(int j=m;j>=p[i];j--)dp1[i][j]=max(dp1[i-1][j],dp1[i-1][j-p[i]]+v[i]);
		for(int j=p[i]-1;j>=0;j--)dp1[i][j]=dp1[i-1][j];
	}
    for(int j=m;j>=0;j--)ans=max(ans,dp1[n][j]);
    for(int i=n;i>=1;i--){
    	for(int j=m;j>=p[i];j--)dp2[i][j]=max(dp2[i+1][j],dp2[i+1][j-p[i]]+v[i]);
		for(int j=p[i]-1;j>=0;j--)dp2[i][j]=dp2[i+1][j];
	}
	for(int i=1;i<=n;i++){
    	for(int j=0;j<=m;j++){
    		dp2[i][j]=max(dp2[i][j-1],dp2[i][j]);
		}
	}
	for(int i=1;i<=n;i++){
		ll noi=0;
		for(int j=0;j<=m;j++){
			noi=max(noi,dp1[i-1][j]+dp2[i+1][m-j]);
		}
		ll havi=0;
		for(int j=0;j<=m-p[i];j++){
			havi=max(havi,dp1[i-1][j]+dp2[i+1][m-p[i]-j]+v[i]);
		}
		if(noi<ans){
            c[i-1]='A';
        }
		else if(havi<ans){
            c[i-1]='C';
        }
		else c[i-1]='B';
	}
    cout<<c;
    return 0;
}
```

---

### 题解 4：AT_abc441_f

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-01-18 20:49
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/xrca8dw5

## 做法
比较适合学完背包和```bitset```后食用。

::::info[```bitset```简述]
整个```bitset```满足位运算```& | ^ ~ >> <<``` 。\
定义方式```bitset<二进制位数>a("十进制数，但会自动转成二进制存在对应位");```。\
可以像数组一样直接查询赋值。\
可以用```a.size()```查询位数。\
```a.set(x)```将第 $x$ 为赋值为 $1$。\
```a.rset(x)```将第 $x$ 为赋值为 $0$。\
```a.flip(x)```翻转第 $x$ 位。\
```a.set()a.rset()a.flip()``` 中不给参数默认全部操作。\
```a.count()``` $1$ 的个数。
::::

然后我们只需要在背包转移的过程中维护两个```bitset```表示。

1. 代价相同的情况下等于当前最优价值的**选择物品情况之并集**。
2. 代价相同的情况下等于当前最优价值的**选择物品情况之交集**。

**如果物品在交集中，说明所有方案里面都有他；如果在并集不在交集中，说明存在一些方案里面有他；如果多不在，说明任何方案里面都没有他。**

然后只需要在背包的过程中一并处理即可，用```bitset```的原因是优化常数。其常数为一般数组的 $\frac{1}{32}$。

最后注意到这里还需要压维。
## 实现
实现上在额为补充一下。

```cpp
dp[1][w[1]]=c[1];
g[1][w[1]].set(1);
f[1][w[1]].set(1);//第一个选择的预处理
for(int i=2;i<=n;i++)
{
    int lt=1-(i%2);
    for(int j=1;j<=T;j++)
    {
        dp[i%2][j]=dp[lt][j];
        g[i%2][j]=g[lt][j];
        f[i%2][j]=f[lt][j];//不选择当前物品

        if(j>=w[i])//可以选择当前物品
        {
            if(dp[i%2][j]<dp[lt][j-w[i]]+c[i])//当前物品可以更新最值
            {
                dp[i%2][j]=dp[lt][j-w[i]]+c[i];
                g[i%2][j]=g[lt][j-w[i]];
                g[i%2][j].set(i);
                f[i%2][j]=f[lt][j-w[i]];
                f[i%2][j].set(i);
            }
            else if(dp[i%2][j]==dp[lt][j-w[i]]+c[i])//当前物品选择要加入考虑
            {
                g[i%2][j].set(i);
                g[i%2][j]|=g[lt][j-w[i]];
                f[i%2][j]&=f[lt][j-w[i]];
                //为什么这里不加f[i%2][j].set(i);？
                //加上后不影响，因为之前到选择的状态一定不包含物品i所以赋值后取交还是没有
            }
        }
    }
}
```
答案最后再将所有为最值的状态在统计在一起。
```cpp
bitset<N>res1,res2;
int ans=0;
bool flag=true;
for(int i=0;i<=T;i++)ans=max(ans,dp[n%2][i]);//找到最值

for(int i=0;i<=T;i++)
{
    if(dp[n%2][i]==ans)//当前状态是最值之一
    {
        if(flag)//之前如果每天统计过，直接赋值
        {
            flag=false;
            res1=g[n%2][i];
            res2=f[n%2][i];
        }
        else
        {
            res1|=g[n%2][i];//或在一起表示存在有方案包含
            res2&=f[n%2][i];//与在一起表示所有方案都包含
        }
    }
}
for(int i=1;i<=n;i++)
{
    if(res2[i])cout<<'A';//上文已阐述
    else if(res1[i])cout<<'B';
    else cout<<'C';
}
```
## 代码
::::success[赛时代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1010;
const int M=5e4+10;
int n,T,w[N],c[N];
int dp[2][M];//前i选j最值
bitset<N>g[2][M];//对应方案之并
bitset<N>f[2][M];//对应方案之交
signed main()
{
    ios::sync_with_stdio(0);
    cout.tie(0);
    cin.tie(0);
    cin>>n>>T;
    for(int i=1;i<=n;i++)cin>>w[i]>>c[i];
    // for(int i=1;i<=n;i++)
    // {
    //     if(c[i]>dp[1][w[i]])
    //     {
    //         dp[1][w[i]]=c[i];
    //         g[1][w[i]].set(i);
    //         f[1][w[i]].set(i);
    //     }
    // }
    dp[1][w[1]]=c[1];
    g[1][w[1]].set(1);
    f[1][w[1]].set(1);
    for(int i=2;i<=n;i++)
    {
        int lt=1-(i%2);
        for(int j=1;j<=T;j++)
        {
            dp[i%2][j]=dp[lt][j];
            g[i%2][j]=g[lt][j];
            f[i%2][j]=f[lt][j];

            if(j>=w[i])
            {
                if(dp[i%2][j]<dp[lt][j-w[i]]+c[i])
                {
                    dp[i%2][j]=dp[lt][j-w[i]]+c[i];
                    g[i%2][j]=g[lt][j-w[i]];
                    g[i%2][j].set(i);
                    f[i%2][j]=f[lt][j-w[i]];
                    f[i%2][j].set(i);
                }
                else if(dp[i%2][j]==dp[lt][j-w[i]]+c[i])
                {
                    g[i%2][j].set(i);
                    g[i%2][j]|=g[lt][j-w[i]];
                    f[i%2][j]&=f[lt][j-w[i]];
                }
            }
        }
    }
    bitset<N>res1,res2;
    int ans=0;
    bool flag=true;
    for(int i=0;i<=T;i++)ans=max(ans,dp[n%2][i]);
    // cout<<ans<<"\n";
    for(int i=0;i<=T;i++)
    {
        if(dp[n%2][i]==ans)
        {
            if(flag)
            {
                flag=false;
                res1=g[n%2][i];
                res2=f[n%2][i];
            }
            else
            {
                res1|=g[n%2][i];
                res2&=f[n%2][i];
            }
        }
    }
    for(int i=1;i<=n;i++)
    {
        if(res2[i])cout<<'A';
        else if(res1[i])cout<<'B';
        else cout<<'C';
    }
    return 0;
}
```
::::

---

### 题解 5：题解：AT_abc441_f [ABC441F] Must Buy

- 作者：wanghuwang666（UID 1179108）
- 发布时间：2026-01-19 15:11
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/yl1p9hlq

题意：有几个物品，选若干个质量小于等于给定的上限，对于每个物品，如果要使最终价值最大，它是否必须选，选不选都可以，还是一定不能选。

考虑动态规划，设 $dp1[i][j]$ 表示从物品 $[1,i]$ 中选出若干个质量不大于 $j$ 价值的最大值。类似地，设 $dp2[i][j]$ 表示从物品 $[i,n]$ 中选出若干个质量不大于 $j$ 价值的最大值。

先预处理出这两个数组和最大价值，记为 $maxn$，就是背包板子。

然后依次考虑每个物品，可以求出强制不选它的最大值，和强制选它的最大值，记为 $maxn1,maxn2$，则：

$$
maxn1=\max\{dp1[i-1][j]+dp2[i+1][m-j]\}\\
maxn2=\max\{dp1[i-1][j]+dp2[i+1][m-j-p[i]]+v[i]\}
$$

然后分类讨论：

* 如果 $maxn2=maxn$，即强制选它没有影响，那么一定属于 `A` 或 `B` 类型。
  * 如果 $maxn1=maxn$，即强制不选它也没有影响，则它属于 `B` 类型。
  * 否则属于 `A` 类型，即不选它会对答案造成影响。
* 否则它是 `C` 类型。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define unsigned long long

using namespace std;

ll dp1[1005][50005];
ll dp2[1005][50005];
int p[1005],v[1005];
int main(){
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>p[i]>>v[i];
	for(int i=1;i<=n;i++){
		for(int j=m;j>=0;j--){
			dp1[i][j]=dp1[i-1][j];
			if(j>=p[i])dp1[i][j]=max(dp1[i][j],dp1[i-1][j-p[i]]+v[i]);
		}
	}
	for(int i=n;i>=1;i--){
		for(int j=m;j>=0;j--){
			dp2[i][j]=dp2[i+1][j];
			if(j>=p[i])dp2[i][j]=max(dp2[i][j],dp2[i+1][j-p[i]]+v[i]);
		}
	}
	for(int i=1;i<=n;i++){
		ll maxn1=-1e9,maxn2=-1e9;
		for(int j=0;j<=m;j++)maxn1=max(maxn1,dp1[i-1][j]+dp2[i+1][m-j]); 
		//maxn1 表示强制不选 i 的最大价值 
		for(int j=0;j<=m-p[i];j++)maxn2=max(maxn2,dp1[i-1][j]+dp2[i+1][m-j-p[i]]+v[i]);
		//maxn2 表示强制选 i 的最大价值 
		if(maxn2==dp1[n][m]){
			if(maxn1==dp1[n][m])printf("B");
			else printf("A");
		}else{
			printf("C");
		}
	}
	return 0;
}
```

---

### 题解 6：题解：[ABC441F] Must Buy

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-01-18 11:45
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/hck2x52w

个人主观 C < A < B < E < F < D < G。D 题两个 `if` 写一起了罚时吃到手软。

- - -

:::info[Hint]{open}
可以假设第 $i$ 件物品有没有选。设正常选的最大收益为 $W$，第 $i$ 件必选时最大收益为 $A$，必不选时最大收益为 $B$。

那么：
- 当 $A\not = W$ 时，第 $i$ 件是 C 类。
- 当 $B\not = W$ 时，第 $i$ 件是 A 类。
- 反之是 B 类。

原因就不用多说了吧。
:::

设状态 $f_{i,j}$ 表示考虑第 $i$ 个物品（正着做），重量和最多为 $j$ 的最大价值。

直接上 01 背包，这你都不会就说不过去了吧。

然后再倒着做 01 背包。设状态 $g_{i,j}$ 表示考虑第 $i$ 个物品（倒着做），重量和最多为 $j$ 的最大价值。  
这你都不会就说不过去了吧。

:::success[Hint 的实现]{open}
考虑第 $i$ 个物体。此时 $W = f_{N,M}$，$A=\max_{j=0}^{M-P_i}(f_{i-1,j}+g_{i+1,M-P_i-j})+V_i$，$B=\max_{j=0}^M(f_{i-1,j}+g_{i+1,M-j})$。

证明一目了然，不言而喻。  
然后按照 Hint 判一下就做完了。
:::

:::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int n, m, p[1010];
ll v[1010], f[1010][50010], g[1010][50010];

int main() {
	cin >> n >> m;
	for (int i = 1 ; i <= n ; i++) cin >> p[i] >> v[i];
	memset(f, 200, sizeof(f));
	memset(g, 200, sizeof(g));
	f[0][0] = g[n + 1][0] = 0;

	for (int i = 1 ; i <= n ; i++)
		for (int j = 0 ; j <= m ; j++) {
			f[i][j] = f[i - 1][j];
			if (j >= p[i]) f[i][j] = max(f[i][j], f[i - 1][j - p[i]] + v[i]);
		}
	for (int i = 0 ; i <= n ; i++)
		for (int j = 1 ; j <= m ; j++)
			f[i][j] = max(f[i][j], f[i][j - 1]);

	for (int i = n ; i ; i--)
		for (int j = 0 ; j <= m ; j++) {
			g[i][j] = g[i + 1][j];
			if (j >= p[i]) g[i][j] = max(g[i][j], g[i + 1][j - p[i]] + v[i]);
		}
	for (int i = 0 ; i <= n ; i++)
		for (int j = 1 ; j <= m ; j++)
			g[i][j] = max(g[i][j], g[i][j - 1]);

	for (int i = 1 ; i <= n ; i++) {
		ll res = v[i];
		for (int j = 0 ; j <= m - p[i] ; j++)
			res = max(res, f[i - 1][j] + g[i + 1][m - p[i] - j] + v[i]);
		if (res != f[n][m]) putchar('C');
		else {
			res = 0;
			for (int j = 0 ; j <= m ; j++)
				res = max(res, f[i - 1][j] + g[i + 1][m - j]);
			if (res != f[n][m]) putchar('A');
			else putchar('B');
		}
	}
	puts("");
	return 0;
}
```
:::

---

### 题解 7：题解：AT_abc441_f [ABC441F] Must Buy

- 作者：EverLasting725（UID 1127328）
- 发布时间：2026-01-19 12:05
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/hhpvymwk

## 题意 

题目等价于：现在有一些物品，每个物品有价格和与之对应的价值，以及拥有的钱数 $M$。设 $V$ 是用 $M$ 元所能获得的最大价值。对于每一个物品求：如果不能选这个物品，对最大价值 $V$ 的影响。

## 思路

遇到有一个不选的这类问题，一般都会使用缺一分治。考虑令 `solve(l, r)` 为 **除了** 从 $l$ 到 $r$ 的贡献之外的贡献，然后可以直接跑背包记录状态，不难发现分治到最底层就是除了这一个数的贡献，复杂度 $O(NM \log N)$。

考虑如何统计答案：如果不选这个物品但是最大价值 $V$ 没有改变，则答案为 $A$；如果不选这个物品但是价值 $V$ 没有改变，并且选了这个物品之后价值 $V$ 仍没有改变，则答案为 $B$，否则为 $C$。

记得开`long long`。

## 代码

```cpp
constexpr int N = 6e4 + 20;
int n, m, p[N], v[N], val, dp[N], V, tmp[60][N];
char b[N]; 
inline void solve(int l, int r, int tt){
	if(l == r){
		if(dp[m] < V) b[l] = 'A';
		else if(dp[m - p[l]] + v[l] == V) b[l] = 'B';
		else b[l] = 'C';
		return;
	}
	int mid = (l + r) >> 1;
	for(int i = 0; i <= m; ++i) tmp[tt][i] = dp[i];
	for(int i = l; i <= mid; ++i) 
		for(int j = m; j >= p[i]; j--) dp[j] = max(dp[j], dp[j - p[i]] + v[i]);
	solve(mid + 1, r, tt + 1);
	for(int i = 0; i <= m; ++i) dp[i] = tmp[tt][i];
	for(int i = mid + 1; i <= r; ++i)
		for(int j = m; j >= p[i]; j--) dp[j] = max(dp[j], dp[j - p[i]] + v[i]);
	solve(l, mid, tt + 1);
	for(int i = 0; i <= m; ++i) dp[i] = tmp[tt][i];
}
signed main(){
	n = rd(), m = rd();
	for(int i = 1; i <= n; ++i) p[i] = rd(), v[i] = rd();
	for(int i = 1; i <= n; ++i)
		for(int j = m; j >= p[i]; --j) 
            dp[j] = max(dp[j], dp[j - p[i]] + v[i]);
	V = dp[m];
	memset(dp, 0, sizeof(dp));
	solve(1, n, 0);
	for(int i = 1; i <= n; ++i) cout << b[i];
    return 0;
}
```

---

### 题解 8：[Solution] 「ABC433-F」Must Buy

- 作者：MindOnFeet_（UID 1784986）
- 发布时间：2026-01-18 08:17
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/oz3qpn0p

- 难度：大约绿（普及+/提高）
- 考点：背包 DP
------------
首先考虑一下一个物品 $i$ 必须选，不必选，一定不能选分别对应哪种条件。
- 设选物品 $i$ 能得到的最大价值为 $v_1$。
- 设不选物品 $i$ 能得到的最大价值为 $v_2$。
-----------
- 若 $v_1<v_2$，即不选 $i$ 得到的比选 $i$ 的更优，所以一定不能选。
- 同理，若 $v_1>v_2$，则一定要选 $i$。
- 若 $v_1=v_2$，即 $i$ 是否选择对最终结果没有影响，则可选可不选。
------------
所以我们可以想到暴力代码：枚举每一个物品 $i$，分别计算一定要选的最大价值和不能选的最大价值，然后比较。此时的时间复杂度是 $O(n^2m)$（枚举每个物品+背包），不能通过。

------------

接下来思考如何优化？我会用到前后缀背包，即正着做一次背包，逆着做一次背包。接下来枚举每一个物品 $i$。
- 若不选，则答案为前 $i-1$ 格物品的前缀背包与 $i+1$ 到 $n$ 的后缀背包所得到最大价值的和。
- 若选择，则先强制选择 $i$，同样的做前后缀背包即可。
- 通过这样的预处理，代码的时间复杂度优化为 $O(n\times m)$，可以通过。
------------
参考代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e3+5,M=5e4+5;
int n,m,p[N];
long long v[N],f[M],g[M],pre[N][M],suf[N][M];
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++) cin>>p[i]>>v[i];
    for(int i=1;i<=n;i++){ // 计算前缀背包
        memcpy(pre[i],pre[i-1],sizeof pre[i]); // 复制
        for(int j=m;j>=p[i];j--) pre[i][j]=max(pre[i][j],pre[i-1][j-p[i]]+v[i]);
    }
    for(int i=n;i>=1;i--){ // 计算后缀背包
        memcpy(suf[i],suf[i+1],sizeof suf[i]);
        for(int j=m;j>=p[i];j--) suf[i][j]=max(suf[i][j],suf[i+1][j-p[i]]+v[i]);
    }
    for(int i=1;i<=n;i++){
        long long without_i=0; // 不选 i 得到最大价值
        for(int j=0;j<=m;j++) without_i=max(without_i,pre[i-1][j]+suf[i+1][m-j]);
        long long with_i=0; // 选 i 得到的最大价值
        if(m>=p[i]){ // 先判断能不能选
            for(int j=0;j<=m-p[i];j++) with_i=max(with_i,pre[i-1][j]+v[i]+suf[i+1][m-p[i]-j]); // 强制选择 i
        }
        // 分类讨论求答案
        if(without_i>with_i) cout<<'C';
        else if(with_i>without_i) cout<<'A';
        else cout<<'B';
    }
    return 0;
}
```

---

### 题解 9：题解：AT_abc441_f [ABC441F] Must Buy

- 作者：I_Love_DS（UID 1118614）
- 发布时间：2026-01-19 12:31
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2z4wp4ds

## 思路

写了个很唐的做法。

好像 01 背包啊喵！分别正着和反着做一遍 01 背包。

对于每个物品，考虑给它左面和右面的物品分配空间。

这样就能知道必选 $i$ 件物品和必不选 $i$ 件物品的最大收益。

好吧这么说还是比较抽象，对着代码讲吧。

## 代码

```cpp
#include <bits/stdc++.h>
#define ll long long
#define pii pair <int, int>
#define pll pair <ll, ll>
#define fi first
#define se second
#define y1 noip200
#define stp(x) fixed << setprecision(x)

using namespace std;

const int N = 1e3 + 50, M = 5e4 + 50, p = 1e9 + 7, inf = 1 << 29;

int n, m;
ll v[N], w[N], f[N][M], g[N][M];

void init() {

}

void solve() {
	cin >> n >> m;
	for (int i = 1; i <= n; i++) cin >> v[i] >> w[i];
	for (int i = 1; i <= n; i++) 
		for (int j = 0; j <= m; j++) {
			f[i][j] = f[i - 1][j];
			if (j >= v[i]) 
				f[i][j] = max(f[i][j], f[i - 1][j - v[i]] + w[i]);
		} // 正着做背包
	for (int i = n; i; i--) 
		for (int j = 0; j <= m; j++) {
			g[i][j] = g[i + 1][j];
			if (j >= v[i]) 
				g[i][j] = max(g[i][j], g[i + 1][j - v[i]] + w[i]);
		} // 反着做背包
	ll mxv = f[n][m];
	for (int i = 1; i <= n; i++) {
		ll val1 = 0;
        // 必须选
		for (int j = 0; j <= m - v[i]; j++) // 分配剩下的空间
			val1 = max(val1, f[i - 1][j] + g[i + 1][m - v[i] - j] + w[i]);
		ll val2 = 0;
        // 必须不选
		for (int j = 0; j <= m; j++) // 分配剩下的空间
			val2 = max(val2, f[i - 1][j] + g[i + 1][m - j]);
		if (val1 == mxv && val2 < mxv) cout << "A";
		if (val1 == mxv && val2 == mxv) cout << "B";
		if (val1 < mxv && val2 == mxv) cout << "C";
	}
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	init();
	int t = 1;
	// cin >> t;
	while (t--) solve();
	return 0;
}

```

---

### 题解 10：题解：AT_abc441_f [ABC441F] Must Buy

- 作者：reinvnt（UID 1420984）
- 发布时间：2026-01-19 12:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/77lk9wp8

## 前言
[我](https://atcoder.jp/users/ztyroy)的开题顺序：BAEFCD。

[大佬](https://atcoder.jp/users/WBJ0429)的开题顺序：EAFBCD。

完全乱搞。
## Solution
我们可以先 DP 一次，找出最大值，对于每个点，分类讨论：
- 如果强制选这个点后无法到达最大值，则输出 `C`；
- 如果强制选这个点后可以到达最大值，且不选这个点无法到达最大值，则输出 `A`；
- 如果强制选这个点后可以到达最大值，且不选这个点也能到达最大值，则输出 `B`；

但每次都重新 DP 显然会超时，所以可以存 DP 数组的前缀和后缀，这样每次直接使用前缀和后缀组合即可。
## Code
```cpp
#include<bits/stdc++.h>

#define ztyroy_AK_ABC_441
#define hyc_qcz_jmr_baoyouwo_AC

#define made_by_ztyroy return 0;
#define int long long

#define rep(i,f,s) for(int i=f;i<=s;i++)
#define fep(i,f,s) for(int i=f;i<s;i++)
#define per(i,f,s) for(int i=f;i>=s;i--)
#define pef(i,f,s) for(int i=f;i>s;i--)

namespace FastIO{
	template <typename T> inline void read(T &x){
		x=0;
		T f=1;
		T c=getchar();
		for(;!isdigit(c);c=getchar()){
			if(c=='-'){
				f=-1;
			}
		}
		for(;isdigit(c);c=getchar()){
			x=(x<<1)+(x<<3)+(c^48);
		}
		x*=f;
	}
	template <typename T> void print(T x){
		if(x<0){
			x=-x;
			putchar('-');
		}
		if(x>9){
			print(x/10);
		}
		putchar((x%10)^48);
	}
}

using namespace std;
using namespace FastIO;
struct node{
	int w;
	int v;
}p[1005];
int n,m,pre[1005][50005],suf[1005][50005],mx,now_mx;
signed main(){
	ztyroy_AK_ABC_441
	hyc_qcz_jmr_baoyouwo_AC
	read(n);
	read(m);
	rep(i,1,n){
		read(p[i].w);
		read(p[i].v); 
	}
	rep(i,1,n){
		rep(j,0,m){
			pre[i][j]=pre[i-1][j];
		}
		rep(j,p[i].w,m){
			pre[i][j]=max(pre[i][j],pre[i-1][j-p[i].w]+p[i].v);
		}
	}
	rep(j,0,m){
		mx=max(mx,pre[n][j]);
	}
	per(i,n,1){
		rep(j,0,m){
			suf[i][j]=suf[i+1][j];
		}
		rep(j,p[i].w,m){
			suf[i][j]=max(suf[i][j],suf[i+1][j-p[i].w]+p[i].v);
		}
	}
	rep(i,1,n){
		now_mx=0;
		rep(j,0,m-p[i].w){
			now_mx=max(now_mx,p[i].v+pre[i-1][j]+suf[i+1][m-p[i].w-j]);
		}
		if(now_mx<mx){
			printf("C");
			continue;
		}
		now_mx=0;
		rep(j,0,m){
			now_mx=max(now_mx,pre[i-1][j]+suf[i+1][m-j]);
		}
		if(now_mx<mx){
			printf("A");
		}
		else{
			printf("B");
		}
	}
	made_by_ztyroy
}
```

---

### 题解 11：题解：AT_abc441_f [ABC441F] Must Buy

- 作者：LJQ0808（UID 1284873）
- 发布时间：2026-01-19 10:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/632714wx

[传送门](https://www.luogu.com.cn/problem/AT_abc441_f)
# 题解
要判断物品 $i$ 是否必须选、可选可不选、还是绝对不能选，我们需要知道两个值：

+ 全局最大价值 $best$ 为所有物品中，总花费 $\le m$ 的最大总价值。

+ 强制不选 $i$ 时的最大价值为 $val_1$ 变量。

+ 强制选 $i$ 时的最大价值为 $val_2$ 变量。

然后比较：

当 $val_1<best$ 时，不选 $i$ 就达不到最优，输出 `A` 字符；

当 $val_2<best$ 时，选了 $i$ 就达不到最优，输出 `C` 字符；

否则输出 `B` 字符。

但对于每个 $i$ 都做一次背包，时间复杂度为 $O(n^2\times m)$ 一定会超时。

我们就可以用前后缀背包技巧！

$predp_{i,j}$ 表示：只考虑前 $i$ 个物品，总花费 $\le j$ 时的最大价值。

用标准背包方式从左到右计算。

$sufdp_{i,j}$ 表示：只考虑从第 $i$ 个到第 $n$ 个物品，总花费 $\le j$ 时的最大价值。

从右往左做背包。

现在要求对每个 $i$ 物品，计算 $val_1$ 和 $val_2$ 的值。

关键技巧：把物品分成三部分：

前 $i-1$ 个物品用 $predp_{i-1,*}$ 表示。

后 $i+1$ 个物品用 $sufdp_{i-1,*}$ 表示。

这样就能快速组合出不含 $i$ 或含 $i$ 的最大价值。

AC code:
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const ll LINF=1e18;
const int N=1e3+5;
const int M=5e4+5;
int n,m;
int cost[N],val[N];
ll pre_dp[N][M],suf_dp[N][M];
signed main(){
	//HAPPY!
	ios_base::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>cost[i]>>val[i];
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			pre_dp[i][j]=pre_dp[i-1][j];
		}
		for(int j=m;j>=cost[i];j--){
			pre_dp[i][j]=max(pre_dp[i][j],pre_dp[i][j-cost[i]]+val[i]);
		}
	}
	ll best=*max_element(pre_dp[n]+1,pre_dp[n]+m+1);
	for(int i=n;i>=1;i--){
		for(int j=1;j<=m;j++){
			suf_dp[i][j]=suf_dp[i+1][j];
		}
		for(int j=m;j>=cost[i];j--){
			suf_dp[i][j]=max(suf_dp[i][j],suf_dp[i][j-cost[i]]+val[i]);
		}
	}
	for(int i=1;i<=n;i++){
		ll val1=0;//without
		for(int j=0;j<=m;j++){
			val1=max(val1,pre_dp[i-1][j]+suf_dp[i+1][m-j]);
		}
		ll val2=-LINF;//within
		if(cost[i]<=m){
			for(int j=0;j<=m-cost[i];j++){
				val2=max(val2,pre_dp[i-1][j]+suf_dp[i+1][m-cost[i]-j]+val[i]);
			}
		}
		if(val1<best){
			cout<<"A";
		}
		else if(val2<best){
			cout<<"C";
		}
		else{
			cout<<"B";
		}
	}
	return 0;
}
```

---

### 题解 12：【01背包、前后缀分解】ABC441F

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-01-17 21:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/sga2h643

# 【01背包、前后缀分解】ABC441F

[原题链接](https://atcoder.jp/contests/abc441/tasks/abc441_f)

## 简要题意

有 $n$ 个物品，第 $i$ 个物品的价格是 $p_i$，价值是 $v_i$，你总共有 $m$ 元钱。

在每个物品至多买一件，且总花费不能超过 $m$ 的情况下，问最大价值是多少。

但是这个问题太简单了，于是本题要问的是，在保证达到最大价值的情况下，每种物品是必须要买（A 类），还是买不买都可以（B 类），还是必须不能买（C 类）。

$n \le 1000,m \le 5 \times 10^4, p_i \le m, v_i \le 10^9$。

## 思路

首先需要用一个 01 背包把最大价值算出来，不妨记为 $maxv$。

然后，我们逐个去看每个物品 $i$ 是什么情况，其实可以枚举这个物品必须买和必须不买，然后快速检查前后缀的最优策略，看看总价值还是否为 $maxv$，即可判断其属于 ABC 中的哪种情况。

我们设 $pre[i][j]$ 为前 $i$ 个物品，总价格不超过 $j$ 的最大价值，$suf[i][j]$ 为第 $i$ 到第 $n$ 个物品，总价格不超过 $j$ 的最大价值。

我们枚举第 $i$ 个物品，看其情况：

- 强制买 $i$ ，则前缀和后缀的物品的总价格不能超过 $m - p[i]$，我们枚举前缀的总价格不超过 $j$，则后缀的价格不能超过 $m - p[i] - j$，这种情况下最大价值是 $mx1 = pre[i - 1][j] + v[i] + suf[i + 1][m - p[i] - j]$。
- 强制不买 $i$，则前缀和后缀的物品的总价格不能超过 $m$，我们枚举前缀的总价格不超过 $j$，则后缀的价格不能超过 $m - j$，这种情况下最大价值是 $mx2 = pre[i - 1][j] + suf[i + 1][m - j]$。

如果 $mx1 < maxv$，说明达到最大值一定不能买 $i$，是 C 类型。

否则，看 $mx2$ 和 $maxv$ 的情况。如果相等，说明可买可不买，是 B 类型，不等则说明必须买才能达到最大值，是 A 类型。

本题给了 1GB 的空间，所以 DP 数组放心开。

## 代码

```cpp
#include <bits/stdc++.h>

#define x first
#define y second

using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;

const int N = 1010;
const int M = 5e4 + 10; 
const int mod = 998244353;

/*
枚举每个物品强制选或者强制不选，能否达到最优解
*/

LL pre[N][M], suf[N][M];
int p[N], v[N];
int n, m;

void solve() {
    cin >> n >> m;
    for (int i = 1; i <= n; i++) {
        cin >> p[i] >> v[i];
    }

    for (int i = 1; i <= n; i++) {
        for (int j = 0; j <= m; j++) {
            pre[i][j] = pre[i - 1][j];
            if (j >= p[i]) {
                pre[i][j] = max(pre[i][j], pre[i - 1][j - p[i]] + v[i]);
            }
        }
    }

    for (int i = n; i >= 1; i--) {
        for (int j = 0; j <= m; j++) {
            suf[i][j] = suf[i + 1][j];
            if (j >= p[i]) {
                suf[i][j] = max(suf[i][j], suf[i + 1][j - p[i]] + v[i]);
            }
        }
    }

    LL max_v = pre[n][m];

    for (int i = 1; i <= n; i++) {
        LL mx1 = 0;
        LL r = m - p[i];
        for (int j = 0; j <= r; j++) {
            mx1 = max(mx1, pre[i - 1][j] + v[i] + suf[i + 1][r - j]);
        }

        LL mx2 = 0;
        for (int j = 0; j <= m; j++) {
            mx2 = max(mx2, pre[i - 1][j] + suf[i + 1][m - j]);
        }

        if (mx1 < max_v) {
            cout << "C";
        } else {
            if (mx2 < max_v) {
                cout << "A";
            } else {
                cout << "B";
            }
        }
    }
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios::sync_with_stdio(false);
    cin.tie(0);
    
    int T = 1;
    // cin >> T;
    while (T--) {
        solve();
    }
    
    return 0;
}
```

---

### 题解 13：题解：AT_abc441_f [ABC441F] Must Buy

- 作者：wurang（UID 836786）
- 发布时间：2026-01-19 07:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5gaoykn0

神仙题。

这个题目看上去就很像背包，不过需要考虑是否选取某个物品能否拿到最优解。

遍历物品 $i$，想到对于物品 $i$ 的前后两部分分别做背包，然后再 $O(m)$ 遍历两边花多少钱合并出最优解。这部是 $O(n \times m)$ 的。

考虑预处理两边的背包。发现在遍历 $i$ 时每次左边都是多一个物品，右边少一个物品。我们可以做一个前缀背包，一个后缀背包，复杂度是 $O(n\times m)$ 的，足以通过本题。

:::success[[submission](https://atcoder.jp/contests/abc441/submissions/72536412) & code]
```cpp
#include <bits/stdc++.h>
#define int long long
#define _ 1005
#define __ 50005

using namespace std;
inline int rd(){int x=0,f=1;char ch=getchar();while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}return x*f;}

int n, m;
int p[_], v[_];
int dp_pre[_][__], dp_suf[_][__];


signed main() 
{
    n = rd(), m = rd();
    for(int i = 1; i <= n; i++) p[i] = rd(), v[i] = rd();
    for(int i = 1; i <= n; i++)
        for(int j = 0; j <= m; j++)
            if(j >= p[i]) dp_pre[i][j] = max(dp_pre[i-1][j], dp_pre[i-1][j - p[i]] + v[i]);
            else dp_pre[i][j] = dp_pre[i-1][j];
    for(int i = n; i >= 1; i--)
        for(int j = 0; j <= m; j++)
            if(j >= p[i]) dp_suf[i][j] = max(dp_suf[i+1][j], dp_suf[i+1][j - p[i]] + v[i]);
            else dp_suf[i][j] = dp_suf[i+1][j];

    for(int i = 1; i <= n; i++)
    {
        int yes = 0, no = 0;
        for(int j = 0; j <= m - p[i]; j++)
            yes = max(yes, dp_pre[i-1][j] + dp_suf[i+1][m - p[i] - j] + v[i]);
        for(int j = 0; j <= m; j++)
            no = max(no, dp_pre[i-1][j] + dp_suf[i+1][m - j]);
        if(yes == dp_pre[n][m] && no < dp_pre[n][m]) cout << "A";
        else if(yes == dp_pre[n][m] && no == dp_pre[n][m]) cout << "B";
        else cout << "C";
    }
    return 0;
}
```
:::

---

### 题解 14：题解：AT_abc441_f [ABC441F] Must Buy

- 作者：Exscallop64_（UID 732034）
- 发布时间：2026-01-18 20:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hidx9142

## 题面简述

给定 $n$ 个物品，每个物品仅有一件，第 $i$ 个物品价格为 $w_i$，价值 $v_i$，以及给定你的钱数 $m$，保证 $\forall i,m \ge w_i$。

你想要在购买物品的总价格不超过 $m$ 的前提下，购买的总价值尽可能大。

对于每个物品 $i$，你需要区分它是以下三类中的哪一类。

+ A 类：你的最优选取方案中必须有 $i$。
+ B 类：你的最优选取方案中可以有 $i$，也可以没有。
+ C 类：你的最优选取方案中必须不选 $i$。

## 思路

显然的 01 背包问题，设你的全局选取方案最多可以总价值为 $V$，并设 $pre(i,j)$ 为 $1 \sim i$ 的物品，总价格不超过 $j$ 的最大收益；$suf(i,j)$ 为 $i \sim n$ 的物品，总价格不超过 $j$ 的最大收益。

考虑拆分成两个命题，如下：

1. 强制不选 $i$ 后，设剩下的 $n - 1$ 个物品最大收益为 $f(i)$，则 $f(i) = V$。
2. 强制选 $i$ 后，剩下的 $n - 1$ 个物品最大收益为 $g(i)$，则 $g(i) = V$。

那么显然，若 1 命题不成立，则 $i$ 为 A 类；若 1 命题成立，并且 2 命题成立，则 $i$ 为 B 类；若 1 命题成立，并且 2 命题不成立，则 $i$ 为 C 类。故考虑如何判断。

对于强制不选 $i$，我们可以拆分成一个前缀和一个后缀，对于两部分的 DP 数组合并，考虑枚举分配给前缀的总价格限制 $x$，则后缀的总价格限制为 $m - x$，容易得出 $f(i) = \max\limits_{x=0}^{m} pre(i-1,x) + suf(i+1,m-x)$。

而强制选 $i$ 的同理，提前令 $m'=m-w_i$ 再做强制不选 $i$ 的问题，最后的最大收益加上 $v_i$ 即可。

而 $pre$ 与 $suf$ 是可以 01 背包预处理的。

具体实现上，为减少空间，可以仅对 $suf$ 预处理，遍历 $1 \sim n$ 时，再顺便降维求解 $pre$。

时间、空间复杂度均为 $O(nm)$。

```cpp
#include<bits/stdc++.h>

using namespace std;

using ll = long long;

const int MAXN = 1e3 + 3, MAXV = 5e4 + 2;

int n, m, w[MAXN], v[MAXN];
ll dp[MAXN][MAXV], f[MAXV];//dp 即为 suf，f 为 pre

ll Calc(int i, int m){
  ll ans = 0;
  for(int j = 0; j <= m; j++){
    ans = max(ans, f[j] + dp[i + 1][m - j]);
  }
  return ans;
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> m;
  for(int i = 1; i <= n; i++){
    cin >> w[i] >> v[i];
  }
  for(int i = n; i >= 1; i--){//预处理
    for(int j = 0; j <= m; j++){
      dp[i][j] = dp[i + 1][j];
      if(j >= w[i]) dp[i][j] = max(dp[i][j], dp[i + 1][j - w[i]] + v[i]);
    }
  }
  for(int i = 1; i <= n; i++){
    ll f1 = Calc(i, m), f2 = Calc(i, m - w[i]) + v[i];//f1 为 f(i)，f2 为 g(i)
    if(f1 != dp[1][m]){
      cout << 'A';
    }else if(f2 == dp[1][m]){
      cout << 'B';
    }else{
      cout << 'C';
    }
    for(int j = m; j >= w[i]; j--) f[j] = max(f[j], f[j - w[i]] + v[i]);//递推
  }
  return 0;
}
``````

---

### 题解 15：题解：AT_abc441_f [ABC441F] Must Buy

- 作者：xuyinxuan2014（UID 1334453）
- 发布时间：2026-01-19 14:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qfu94lzn

[题目传送门](https://www.luogu.com.cn/problem/AT_abc441_f)

### 题意：
给你 $$n$$ 件商品，第 $$i$$ 件的价格为 $$p_i$$，价值为 $$v_i$$，总价不能超过 $$m$$ 元。

接下来让你判断第 $$i$$ 件商品处于以下哪一类：

* 类别 $$A$$：为了价值最大化，该商品必须被选中。
* 类别 $$B$$：为了价值最大化，该商品可以被选中也可以不被选中。
*  类别 $$C$$：为了价值最大化，该商品绝对不能选中。

### 思路：

用 $$pre[i][j]$$ 表示只考虑前 $$i$$ 件商品，总价格为 $$j$$ 的最大价值。用 $$suf[i][j]$$ 表示只考虑前 $$n-i+1$$ 件商品，总价格为 $$j$$ 的最大价值。

然后遍历每一件商品，用 $$maxn$$ 表示选商品 $$i$$ 的最大总价值，用 $$maxn1$$ 表示必须选商品 $$i$$ 的最大总价值。如果 $$maxn$$ 小于 $$m$$，就说明不选商品 $$i$$ 的最大总价值会小于选 $$i$$ 的，所以是类型 $$A$$。如果 $$maxn1$$ 小于 $$m$$，说明选商品 $$i$$ 会使最大总价值变小，所以是类型 $$C$$。否则就是类型 $$B$$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define lowbit(x) ((x)&-(x))
const int NR=1e3+5,MR=5e4+1;
int n,m,p[NR],v[NR],pre[NR][MR],suf[NR][MR];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++) cin>>p[i]>>v[i];
    for(int i=1;i<=n;i++){
    	for(int j=m;j>=0;j--) pre[i][j]=pre[i-1][j];
    	for(int j=m;j>=p[i];j--){
    		pre[i][j]=max(pre[i][j],pre[i-1][j-p[i]]+v[i]);
		}
	}
	for(int i=n;i>=1;i--){
    	for(int j=m;j>=0;j--) suf[i][j]=suf[i+1][j];
    	for(int j=m;j>=p[i];j--){
    		suf[i][j]=max(suf[i][j],suf[i+1][j-p[i]]+v[i]);
		}
	}
	for(int i=1;i<=n;i++){
		int maxn=0,maxn1=0;
		for(int j=0;j<=m;j++) maxn=max(maxn,pre[i-1][j]+suf[i+1][m-j]); 
		if(m>=p[i]){
			for(int j=0;j<=m-p[i];j++) maxn1=max(maxn1,pre[i-1][j]+suf[i+1][m-p[i]-j]); 
			maxn1+=v[i];
		}
		if(maxn<pre[n][m]) cout<<"A";
		else if(maxn1<pre[n][m]) cout<<"C";
		else cout<<"B";
	}
    return 0;
}
```

---

### 题解 16：题解：AT_abc441_f [ABC441F] Must Buy

- 作者：SClan_Official（UID 911054）
- 发布时间：2026-01-19 13:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e76q1qcd

典中典板子题吧。

你会发现背包这个东西满足交换律和结合律，也就是说你改变物品的顺序并不影响结果。这个东西也是可合并的。无论是总重量恰好为某一个值的背包还是至多为某一个值的背包都是满足的。

显然一个物品必选等价于，如果规定它必然不选，那么一定达不到最优解。也就是对所有除了它的物品做一个背包（重量限制为 $M$），结果达不到原本的最优解。

一个物品必然不选等价于，如果规定它必须选择，那么得到的最优解一定劣与原本的最优解。也就是设其重量为 $w$，价值为 $v$，那么对于除了它之外的物品做一个重量限制为 $M-w$ 的背包，结果加上 $v$ 也达不到最优解。

如果不是上面两种情况，那就显然是可选可不选。

所以我们考虑如何快速求出不包含某个元素的背包。

我们发现，去掉 $i$ 就相当于选择 $i$ 之前和之后的元素。我们就 dp 出一个前缀背包数组和后缀背包数组，对其进行合并。

然而我们发现这样时间复杂度会爆炸。合并是 $\mathcal O(M^2)$ 的。但是我们只需要知道合并的一个前缀最大值，所以我们实际上预处理前缀最大值背包和后缀最大值背包（即，限定了重量的上限而不是重量本身），这样我们只需要求出合并后的结果的一个位置的值就行了。这个是 $\mathcal O(M)$ 的。

总时间复杂度是 $\mathcal O(NM)$。

:::info[代码&提交记录]

[submission](https://atcoder.jp/contests/abc441/submissions/72589418)。

```cpp
#include <cstdio>
#include <cstring>
#include <algorithm>

using namespace std;

long long premx[1005][50005], sufmx[1005][50005];
long long p[1005], v[1005], merged[50005];

int main()
{
	int n, m;
	scanf("%d%d", &n, &m);
	for (int i = 1; i <= n; i++)
	{
		scanf("%lld%lld", p + i, v + i);
	}
	memset(premx, -0x3f, sizeof premx);
	memset(sufmx, -0x3f, sizeof sufmx);
	memset(premx[0], 0, sizeof premx[0]);
	memset(sufmx[n+1], 0, sizeof sufmx[n+1]);
	for (int i = 1; i <= n; i++)
	{
		for (int j = m; j >= 0; j--)
		{
			premx[i][j] = premx[i - 1][j];
			if (j >= p[i]) premx[i][j] = max(premx[i][j], premx[i - 1][j - p[i]] + v[i]);
		}
		for (int j = 1; j <= m; j++)
		{
			premx[i][j] = max(premx[i][j], premx[i][j - 1]);
		}
	}
	for (int i = n; i >= 1; i--)
	{
		for (int j = m; j >= 0; j--)
		{
			sufmx[i][j] = sufmx[i + 1][j];
			if (j >= p[i]) sufmx[i][j] = max(sufmx[i][j], sufmx[i + 1][j - p[i]] + v[i]);
		}
		for (int j = 1; j <= m; j++)
		{
			sufmx[i][j] = max(sufmx[i][j], sufmx[i][j - 1]);
		}
	}
	long long ans = premx[n][m];
	for (int i = 1; i <= n; i++)
	{
		long long maxn = 0;
		for (int k = 0; k <= m; k++)
		{
			if (premx[i - 1][k] + sufmx[i + 1][m - k] > maxn) maxn = premx[i - 1][k] + sufmx[i + 1][m - k];
		}
		if (maxn < ans)
		{
			putchar('A');
			continue;
		}
		maxn = 0;
		for (int k = 0; k <= m - p[i]; k++)
		{
			if (premx[i - 1][k] + sufmx[i + 1][m - p[i] - k] > maxn) maxn = premx[i - 1][k] + sufmx[i + 1][m - p[i] - k];
		}
		if (maxn + v[i] < ans)
		{
			putchar('C');
		}
		else putchar('B');
	}
	return 0;
}
```

:::

---

### 题解 17：题解：AT_abc441_f [ABC441F] Must Buy

- 作者：anke2017（UID 1076971）
- 发布时间：2026-01-19 11:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9b8rehjf

这 F 怎么也这么水啊。

容易发现，这个问题不弱于背包问题求一组方案，所以时空复杂度下界不小于 $O(nm)$。

我们可以记 $f_{k,l}$ 表示选了前 $k$ 个物品（后面的还没决定）后，还剩下 $l$ 的容量，最后能不能到达最优解。然后按照 $0-1$ 背包的转移方程倒推回去，就可以发现

$$
f_{k,l}=\max{([dp_{k,l}+v_{k+1}=dp_{k+1,l+p_{k+1}}]f_{k+1,l+p_{k+1}},[dp_{k,l}=dp_{k+1,l}]f_{k+1,l})},k<n
$$

对应着下一步的两个选择：选这个商品还是不选。

对于某一个商品，如果上式在转移的过程中，始终是左边取得最大值（右边始终为 $0$），那这个物品就一定得选了。

如果有一些时候右边能取 $1$，一些时候左边能取 $1$，就是可选可不选了。

如果左边始终不能取得呢？那就是不选这个商品一定最优，一定不能选了。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long 
int dp[1010][50101];
int p[1010];
int v[1010];
int n,m;
char ans[1010];
int flg[50101],tmp[50101];
signed main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>p[i]>>v[i];
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<p[i];j++)dp[i][j]=dp[i-1][j];
		for(int j=p[i];j<=m;j++)
			dp[i][j]=max(dp[i-1][j],dp[i-1][j-p[i]]+v[i]);
	}
	long long maxn=0;
	for(int i=m;i;i--){
		if(dp[n][i]>maxn)maxn=dp[n][i];
	}
//求出了最优解
	for(int i=m;i;i--)
		if(dp[n][i]==maxn)flg[i]=1;
//求出了初始时的 f 数组，或者说 f[n] 数组
	for(int i=n;i;i--){
		for(int j=0;j<=m;j++)tmp[j]=0;
		bool flg1=0,flg2=0;
		for(int j=0;j<=m;j++)
			if(flg[j]){
				if(dp[i][j]==dp[i-1][j])flg2=1,tmp[j]=1;//不选能取得最优
				if(j>=p[i]&&dp[i][j]==dp[i-1][j-p[i]]+v[i])flg1=1,tmp[j-p[i]]=1;//选了能取得最优，注意跟上面不矛盾
			}
		for(int i=0;i<=m;i++)flg[i]=tmp[i];
		if(flg1&&!flg2)ans[i]='A';
		else if(flg1)ans[i]='B';
		else ans[i]='C';
	}
	for(int i=1;i<=n;i++)cout<<ans[i];
	return 0;
}
```

---

