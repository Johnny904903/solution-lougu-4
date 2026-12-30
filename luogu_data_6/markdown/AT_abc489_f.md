# AT_abc489_f [ABC489F] Koch Curve

- 难度：省选/NOI−（difficulty=6）
- 标签：贪心, 分治, 矩阵乘法, 平面几何
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc489_f

## 题目描述

给定一个由字符 `F`、`L` 和 `R` 组成的字符串 $S$，一个非负整数 $K$，以及一个正整数 $W$。

按照如下规则定义 $K+1$ 个字符串 $T_0, T_1, \ldots, T_K$：

- $T_0=$ `F`
- 对于每个 $i=0,1,\ldots,K-1$，将 $T_i$ 中的每一个 `F` 替换为字符串 $S$，从而得到 $T_{i+1}$。

令 $T$ 为字符串 $T_K$ 的前 $W$ 个字符。

初始时，高桥位于坐标平面上的点 $(0,0)$，面向点 $(1,0)$。他从左到右读取字符串 $T$ 中的字符，并根据每个字符执行相应的动作：

- 若字符为 `F`，则向前移动 $1$ 个单位。
- 若字符为 `L`，则向左转 $60^\circ$。
- 若字符为 `R`，则向右转 $60^\circ$。

在开始之前，高桥可以从 $T$ 中删除任意数量的 `F`。请计算他至少需要删除多少个 `F`，才能在执行完剩余的所有动作后回到原点 $(0,0)$。

## 输入格式

第一行一个字符串 $S$。

第二行两个整数 $K,W$。

## 输出格式

输出高桥为了最终回到原点，至少需要从 $T$ 中删除的 `F` 的数量。

## 样例

### 样例输入 #1

```text
FLFRRFLF
3 148
```

### 样例输出 #1

```text
34
```

### 样例输入 #2

```text
FF
100 10000000000
```

### 样例输出 #2

```text
10000000000
```

### 样例输入 #3

```text
FFFLLLFRFFFLFFFFFRFFFFFFFFFFLFFRRFLFFFFFFFFFRFFFFF
74 998244353998244353
```

### 样例输出 #3

```text
138971
```

## 提示

### 样例 1 解释

如果高桥没有从 $T$ 中删除任何的 `F`，他就会遵循下图所示的路径。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc489_f/6bbd1d7c3b3481acc2a3ffe953bf526d4e1eb6dde048db4efede580330d85c9f.png)

例如，他可以通过删除下图以红色虚线所示的 $34$ 个 `F` 操作以回到原点。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc489_f/66cb20f79ec8eb67d90aab9f2cbbe11d7375a19bb7da61000571a60bacb79d30.png)

此时，他的路径如下图所示。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc489_f/5fbc375a571e8b66e273c92d283f40498cd281c1edc6735efee8e37e1494b8a1.png)

通过删除 $33$ 个或更少个 `F`，无法使其最终停留在原点，因此输出 `34`。

### 样例 2 解释

必须从 $T$ 中删除全部 $10000000000$ 个 `F`。

注意，答案可能无法用 $32$ 位整数表示。

### 数据范围

- $S$ 是一个仅由 `F`、`L` 和 `R` 组成的字符串。
- $1\le|S|\le100$，其中 $|S|$ 表示 $S$ 的长度。
- $0\le K\le100$
- $1\le W\le10^{18}$
- 题目中所定义的 $T_K$ 的长度至少为 $W$。
- $K$ 和 $W$ 均为整数。

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_abc489_f [ABC489F] Koch Curve

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-12-20 22:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kztxf3cj

到底是什么人在说 $K=0$！！！

---

由于转角为 $60$ 度，因此 `F` 至多有 $6$ 种方向，可以用 $0\sim5$ 来表示。

发现 $K+1$ 个字符串中的 `L` 和 `R` 的效果是一样的，因此我们考虑计算出每一个字符串里的 `F` 的效果是什么。根据题意，我们需要储存的效果有如下几种：

- 每个方向走的步数；
- 转角的度数；
- 所用的字符数。

而 $T_K$ 中的 `F` 效果就是走一步，因此我们可以倒过来依次求出每一个字符串中 `F` 的效果。注意所用的字符数可能会爆 long long。

然后我们可以从头开始模拟这些操作，如果还剩有足够的字符数就直接走，否则就进入下一个字符串。

于是我们就求出了我们向六个方向分别走了多少步了。显然这六个方向的步数之和不会超过 $10^{18}$。

手模一下可以发现 $0$ 和 $3$，$1$ 和 $4$，$2$ 和 $5$ 互为逆方向，而 $0,2,4$ 和 $1,3,5$ 均构成一个三角形，这些组合均可回到原点。

因此问题转化为了有六种数，每次可以按上述方式同时删除若干个数，问最终最少会剩下几个数。

大胆猜测三分三角形的个数是对的。这里给出简要证明。显然如果知道两个三角形有多少个就可以直接 $O(1)$ 求出答案。不妨钦定当前状态为最优状态，每当我们减少一个三角形时，必定会有至少两个数无法删去（否则当前状态不是最优状态），也就说明这两个数没有逆方向的数，因此当我们不断减少三角形时，留下来的数只会越来越多。增加三角形同理。而同时增加或减少两种三角形的个数不会影响答案，由于有至少两个数没有逆方向的数，增加一个减少另一个是更劣的，故三角形的个数与最终答案呈凹函数图像。

因此直接三分套三分即可。时间复杂度为 $O(|S|K+\log_3^2W)$。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
constexpr int N=102;
string s;
int k,w,a[6],num[N],ans,minn,b[6],c[6],mn;
struct node
{
	int a[6],p;
}f[N],now;
inline node add(node x,node y)noexcept
{
	node z=x;
	for(int i=0;i<6;i++)z.a[(x.p+i)%6]+=y.a[i];
	z.p=(z.p+y.p)%6;
	return z;
}
inline int checkk(int x)noexcept
{
	ans=0;
	for(int i=0;i<6;i++)c[i]=b[i];
	c[1]-=x,c[3]-=x,c[5]-=x;
	for(int i=0;i<3;i++)
	{
		int y=min(c[i],c[i+3]);
		c[i]-=y,c[i+3]-=y;
	}
	for(int i=0;i<6;i++)ans+=c[i];
	minn=min(minn,ans),mn=min(mn,ans);
	return ans;
}
inline int check(int x)noexcept
{
	for(int i=0;i<6;i++)b[i]=a[i];
	b[0]-=x,b[2]-=x,b[4]-=x,mn=1e18;
	int sl=0,sr=min({b[1],b[3],b[5]});
	checkk(0),checkk(sr);
	while(sl+100<sr)
	{
		int lmid=(2*sl+sr)/3,rmid=(sl+2*sr)/3;
		if(checkk(lmid)<checkk(rmid))sr=rmid;
		else sl=lmid;
	}
	for(int i=sl;i<=sr;i++)checkk(i);
	return mn;
}
signed main()
{
	cin>>s>>k>>w,f[k].a[0]=1,num[k]=1;
	if(!k)//到底是什么人在说 K=0！！！ 
	{
		cout<<1;
		return 0;
	}
	for(int i=~-k;i;i++)
	{
		for(auto j:s)
		{
			if(j=='F')f[i]=add(f[i],f[i+1]),num[i]+=num[i+1];
			else if(j=='L')f[i].p=(f[i].p+1)%6,num[i]++;
			else f[i].p=(f[i].p+5)%6,num[i]++;
			if(num[i]>w)num[i]=w+1;
		}
	}
	for(int i=1,j=0;w&&j<(int)s.size();)
	{
		if(s[j]=='F')
		{
			if(w<num[i])
			{
				i=-~i,j=0;
				continue;
			}
			w-=num[i],now=add(now,f[i]);
		}
		else if(s[j]=='L')w--,now.p=(now.p+1)%6;
		else w--,now.p=(now.p+5)%6;
		j++;
	}
	for(int i=0;i<6;i++)a[i]=now.a[i],ans+=a[i];
	minn=ans;
	int sl=0,sr=min({a[0],a[2],a[4]});
	check(0),check(sr);
	while(sl+100<sr)
	{
		int lmid=(2*sl+sr)/3,rmid=(sl+2*sr)/3;
		if(check(lmid)<check(rmid))sr=rmid;
		else sl=lmid;
	}
	for(int i=sl;i<=sr;i++)check(i);
	cout<<minn;
	return 0;
}
/*
code Leviathan - kanone FBD 14
▓             -   ∞   FBD 15
*/
```

:::

---

### 题解 2：题解：AT_abc489_f [ABC489F] Koch Curve

- 作者：Big_Dinosaur（UID 835600）
- 发布时间：2026-12-22 15:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f8fzydpn

首先，如果字符串给定，那么怎么做？

令向右方向记为 $0$ 方向，向右旋转 $60^\circ$ 之后方向为 $1$，再向右旋转方向依次为 $2,3,4,5$，那么，字符 `L` 就是方向减 $1$ 后模 $6$，`R` 就是方向加 $1$ 后模 $6$。接下来记录每一个方向上分别走了多少步。每一个 `F` 就是对应方向步数加一。

这样你可以得到六个方向上分别前进了多少步，记为 $c_0,c_1,c_2,c_3,c_4,c_5$。注意到方向 $0,3$，方向 $2,5$，方向 $4,1$ 在同一直线。令 $0,2,4$ 为这条直线的正方向，那么这三条直线上一共前进了 $c_0-c_3,c_2-c_5,c_4-c_1$ 步，如果为负数表示后退。令 $0$ 方向为坐标 $x$ 轴正方向，走完回到原点意味着：

- 横坐标变化量为 $0$，$(c_0-c_3)-(c_2-c_5)\cos 60^\circ-(c_4-c_1)\cos 60^\circ=0$。
- 纵坐标变化量为 $0$，$(c_4-c_1)\sin 60^\circ-(c_2-c_5)\sin 60^\circ=0$。

由第二个式子得出 $c_4-c_1=c_2-c_5$，带入第一个式子得到 $(c_0-c_3)-2(c_2-c_5)\cos 60^\circ=(c_0-c_3)-(c_2-c_5)=0$。也就是说，$c_0-c_3=c_2-c_5=c_4-c_1$。

现在回到原问题，现在可以删掉 `F`，相当于可以选择 $c_0 \sim c_5$ 任意一个不为 $0$ 的减一。如果减 $c_0,c_2,c_4$ 相当于对应直线方向减一，如果减 $c_1,c_3,c_5$ 相当于对应直线方向加一。目标是让三条直线的步数相等。设最后前进的步数为 $x$，目标是最小化 $|c_0-c_3-x|+|c_2-c_5-x|+|c_4-c_1-x|$。由于 $c_0 \sim c_5$ 非负，$x$ 需要满足 $-\min(c_1,c_3,c_5)\leq x\leq \min(c_0,c_2,c_4)$。

接下来就简单了，如果 $c_0-c_3,c_2-c_5,c_4-c_1$ 的中位数符合至于要求，则选取中位数一定最优。否则，最优的选法为 $x$ 值域的两个端点之一。

现在就是求出 $c_0\sim c_5$ 了。这是经典的。定义 $f(k,l)$ 为如果初始方向为 $0$，字符串为 $T_k$ 的前 $l$ 个字符，最后的方向 $d$ 以及 $c_0 \sim c_5$。那么，如果初始方向改成 $x$，则最后的方向变成 $(d+x)\bmod 6$，同时 $c_0\sim c_5$ 向右循环移动 $x$ 位。遇到 `L` 和 `R`，旋转方向并将 $l$ 减一，如果遇到 `F`，当 $k=1$ 在对应方向前进一步并将 $l$ 减一，否则递归 $f(k-1,\min(l,len_{k-1}))$ 并将 $l$ 减去 $\min(l,len_{k-1})$，其中 $len_{k-1}$ 使 $T_{k-1}$ 的长度，当然这个长度可以很长但是这里用不到，可以对一个大于 $10^{18}$ 的数取 $\min$。这个取 $\min$ 的数后面使用 $2\times 10^{18}$。

直接模拟复杂度仍然不对。不过加一个记忆化即可。当 $l=len_k$ 时记录答案，如果后面有调用了 $f(k,len_k)$，直接返回答案。这样每一个 $k$ 至多只会计算 $2$ 次。

然后就是 $len_k$ 的递推，设 $cnt_k$ 为 $T_k$ 中 `F` 的个数与 $2\times 10^{18}$ 的较小值，则有：$len_k=len_{k-1}+cnt_{k-1}(len_1-1),cnt_k=cnt_1cnt_{k-1}$。而 $len_1,cnt_1$ 就是 $S$ 的长度和 `F` 的个数。

需要判 $k=0$。

:::info[AC code]
```cpp
#include<bits/stdc++.h>
#define int __int128
#define fi first
#define se second
#define pii pair<int,int>
#define mp make_pair
#define pb push_back
using namespace std;
namespace IO{
    char ibuf[(1<<21)+5],*iS,*iT;
    #if ONLINE_JUDGE
        #define getch() (iS==iT?iT=(iS=ibuf)+fread(ibuf,1,(1<<21)+5,stdin),(iS==iT?EOF:*iS++):*iS++)
    #else
        #define getch() getchar()
    #endif
    inline int r(){
        int o=1,p=0;
        char c=getch();
        while(c<'0'||c>'9'){if(c=='-')o=-1;c=getch();}
        while(c>='0'&&c<='9'){p=(p<<1)+(p<<3)+(c^48);c=getch();}
        return o*p;
    }
    inline char gc(){char q=getch();while(q<=' ')q=getch();return q;}
    inline string gs(){string s="";char g=getch();while(g<=' ')g=getch();while(g>' '){s+=g;g=getch();}return s;}
    inline void Wi(int a){
        if(a==0)return;
        if(a<0){a=-a;putchar('-');}
        Wi(a/10);putchar((a%10)^48);
    }
    inline void wln(int a){if(a==0)putchar('0');else Wi(a);putchar('\n');}
    inline void w(int a){if(a==0)putchar('0');else Wi(a);}
    inline void ww(int a){if(a==0)putchar('0');else Wi(a);putchar(' ');}
}
using namespace IO;
const int N=103,inf=2e18;
namespace D1n0{
    string s;
    int k,w,cntf,len[N],cnt[N];
    struct stu{
        int k;
        int dir[6];
    };
    inline stu operator+(stu x,stu y){
        stu ans=x;
        ans.k=(x.k+y.k)%6;
        for(int i=0;i<6;++i)ans.dir[(i+x.k)%6]+=y.dir[i];
        return ans;
    }
    stu F={0,{1,0,0,0,0,0}};
    stu L={5,{0,0,0,0,0,0}};
    stu R={1,{0,0,0,0,0,0}};
    stu f[N];
    bool p[N];
    inline stu calc(int k,int l){
        if(l==len[k]&&p[k])return f[k];
        bool sp=0;
        if(l==len[k])p[k]=1,sp=1;
        stu ans={0,{0,0,0,0,0,0}};
        for(char c:s){
            if(c=='L')ans=ans+L,--l;
            else if(c=='R')ans=ans+R,--l;
            else if(c=='F'){
                if(k==1)ans=ans+F,--l;
                else ans=ans+calc(k-1,min(l,len[k-1])),l-=min(l,len[k-1]);
            }
            if(!l)break;
        }
        if(sp)f[k]=ans;
        return ans;
    }
    inline void _(){
        s=gs();k=r();w=r();
        if(k==0){wln(1);return;}
        cntf=0;
        for(char c:s)if(c=='F')++cntf;
        len[1]=s.size();cnt[1]=cntf;
        for(int i=2;i<=k;++i){
            cnt[i]=min(inf,cnt[i-1]*cntf);
            len[i]=min(inf,len[i-1]+cnt[i-1]*(s.size()-1));
        }
        stu ans=calc(k,w);
        int A=ans.dir[0]-ans.dir[3];
        int B=ans.dir[2]-ans.dir[5];
        int C=ans.dir[4]-ans.dir[1];
        int mid=A+B+C-min({A,B,C})-max({A,B,C});
        int qL=-min({ans.dir[1],ans.dir[3],ans.dir[5]});
        int qR=min({ans.dir[0],ans.dir[2],ans.dir[4]});
        if(qL<=mid&&mid<=qR)wln(llabs(A-mid)+llabs(B-mid)+llabs(C-mid));
        else wln(min(llabs(A-qL)+llabs(B-qL)+llabs(C-qL),llabs(A-qR)+llabs(B-qR)+llabs(C-qR)));
    }
}
signed main(){
    D1n0::_();
}
```
:::

---

### 题解 3：e^ipi+1=0

- 作者：osmium_dust（UID 1122046）
- 发布时间：2026-12-23 15:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o5402smd

首先，我们考虑最终生成出来的线条图像每种 $F$ 的方向。一个显然的结论是只存在 $6$ 种 $F$ 的方向，因为 $60\degree$ 走六步就能转一圈。

注：因为 $60\degree$ 与复杂度分析有关，下文记作 $\phi$。

如果我们知道每种 $F$ 出现多少次，并且知道最终走到了哪里，好像可以贪心去做。

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/ge9u0nf0.webp)

我们设上面图片标注 $i$ 的向量是 $a_i$。（懒得打上箭头了）

不妨设最终位移向量在 $a_0$ 和 $a_1$ 之间。如果你是高中生，并且预习/学过文化课，那么你应该知道根据向量分解定理，位移可以被分解为 $xa_0+ya_1$，且 $x,y\in \mathbb{Z_+}$。

那么，问题就变成了我要在 $a_i$ 中选择尽可能少的向量去掉，使得他们的和是位移。这是可以贪心的。

如果 $a_0$ 的数量大于等于 $x$，那么就能直接用 $x$ 个 $a_0$ 拼出来这个分量。剩余的部分只能用 $a_1$ 和 $a_2$ 两个向量拼出来这个方向的分量。容易发现其他向量的使用在这个分量上是不优秀的。

对于 $a_1$ 的讨论同理。只不过改成了 $a_2+a_0=a_1$。

那么怎么获得最终位移和每种向量出现多少次呢？

我们发现，如果用一个行向量来描述朝向和六种方向出现次数，似乎 $F,L,R$ 都可以写成矩阵的样子。具体的，我们令行向量 $v=(M,H)$，$M_i,i\in[0,5]$ 含义为 $a_i$ 出现的次数，$H_i$ 中只有一个为 $1$，含义为当前朝向是 $a_i$。

则：
$$F:M'=M+H\\
R:H_i=H_{(i+1)\mod 6}\\
L:H_i=H_{(i-1)\mod 6}
$$
我们发现他们都是线性变换。
:::warning[如果你真的想知道矩阵长啥样子]
约定矩阵中的 $\cdot$ 表示 0。

$$
A_F=\left(\begin{array}{cccccc|cccccc}
1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\hline
1&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&1
\end{array}\right)
$$

$$
A_L=\left(\begin{array}{cccccc|cccccc}
1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\hline
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1\\
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot
\end{array}\right)
$$

$$
A_R=\left(\begin{array}{cccccc|cccccc}
1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot\\
\hline
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1\\
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot&\cdot\\
\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&\cdot&1&\cdot
\end{array}\right)
$$
:::
所以这个操作是线性的，满足**结合律**。

但是我们并不需要真的写一个 $12\times 12$ 的矩阵乘法。只需要维护七个变量，$M_{[0,5]}$ 和朝向。拼接的时候前半段直接继承，后半段所有向量以前半段朝向转向，朝向直接相加即可。

因为可以归约到矩阵乘法，满足结合律，所以这么做是对的。

我们先把 $T_{[0,k]}$ 全部求出来。这个暴力拼接就行。复杂度是 $O(|S|k\frac{2\pi}{\phi})$。

顺便把 $T_{[0,k]}$ 的长度求出来，显然有 $L_i=cnt_{L,R}+cnt_F\times L_{i-1}$。
 
然后我们贪心的求出最终串。首先在 $T_k$ 这一层，一个 $F$ 长度为 $L_{k-1}$，$L,R$ 长度均为 $1$，按位遍历，直到长度小于该字符所用长度。如果该字符是 $L,R$，则该串处理完毕。否则，该字符是 $F$，进入下一层处理就好了！

最多处理 $k$ 层，每层 $|S|$ 个字符。复杂度是 $O(|S|k\frac{2\pi}{\phi})$ 的！

总的复杂度是 $O(|S|k\frac{2\pi}{\phi})$ 的！

最后讲一下怎么贪心比较方便。

直接在串的最左边拼接 $L$（显然不对答案造成影响）直到符合我们的要求即可。

---

### 题解 4：题解：[ABC489F] Koch Curve

- 作者：No_Rest（UID 550821）
- 发布时间：2026-12-22 20:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0qh3tboy

感觉是很无聊细节巨多的缝合题啊，调了半天最后一分钟险过。就是只给绿是不是有点过分了。

首先注意到 `F` 只有六种方向，而且 `F` 之间的先后关系不影响最终是否能回到原点，所以我们只需要求出六种 `F` 的数量即可。考虑先求出这个东西然后再求答案。

把最终得到的字符串抽象成一个 $K+1$ 层的 $|S|$ 叉树，每一层 `F` 对应的结点会有 $|S|$ 个儿子，对应 $S$。那么问题转化为求这棵树的前 $W$ 个叶子里六种方向的 `F` 数量。

考虑遍历 $S$。当遇到 `L` 和 `R` 时我们可以维护当前方向，而遇到 `F` 时将会面对一棵 $K-1$ 层的完整的树。我们关心的是这里面有多少个叶子、叶子中六种方向的 `F` 数量以及这棵树对方向的变化量，而这些东西都可以递推预处理出来。所以面对这棵 $K-1$ 层的完整的树时，我们可以计算第 $W$ 个叶子在不在这棵子树内，如果不在的话就加上这棵子树对六种方向的 `F` 数量和当前的方向的贡献然后继续往后遍历，如果在的话就归约成了一个规模为 $K-1$ 层的子问题。于是就可以递归地解决这个问题了。

接下来我们得到了 $0^\circ$、$60^\circ$、$120^\circ$、……、$300^\circ$ 的 `F` 数量，考虑怎么删去最少的 `F` 个数使得可以回到原点。首先显然相反方向的 `F` 会抵消，所以可以直接记 $c_0$ 为 $0^\circ$ 的 `F` 减去 $180^\circ$ 的 `F` 数量，$c_1$ 和 $c_2$ 同理。然后发现一个 $0^\circ$ `F`、一个 $120^\circ$ `F`、一个 $240^\circ$ `F` 恰能构成一个正三角形回到原点，而且如果 $c_0$，$c_1$，$c_2$ 中恰有一个是 $0$ 那么不可能回到原点（不妨设 $c_2=0$，则因为 $c_0$ 不会改变 $y$ 坐标，$c_1 \neq 0$，所以走完之后 $y$ 坐标必不为 $0$）。发现这个 $240^\circ$ 使得 $c_1$ 和 $c_0$，$c_2$ 不太对称，故修改 $c_1$ 的定义为 $240^\circ$ 的 `F` 减去 $60^\circ$ 的 `F` 数量。

于是感性理解的话，一个三角形会给 $c_0$，$c_1$，$c_2$ 都消掉 $1$，然后我们其实就是重复消若干次，最后耗费 $|c_0|+|c_1|+|c_2|$ 的代价删去剩下的 `F`。钦定我们要消 $p$ 次（$p$ 可以小于 $0$，对应按反方向消），那么代价即为 $|c_0-p|+|c_1-p|+|c_2-p|$，根据小学奥数，$p$ 取中位数时上述代价取到最小值。但是注意不能把某个方向的 `F` 消成负数个，所以 `F` 的数量会对 $p$ 有个上下界约束。不过取不到 $p$ 时也是越接近 $p$ 代价越小，所以直接让 $p$ 跟上界取 $\min$、跟下界取 $\max$ 即可。

注意一百层的时候实际长度会巨大，所以只保留每一层的前 $10^{18}$ 个结点即可，同时因为有乘法，所以要开 `__int128`。

```cpp
#include<iostream>
#include<algorithm>
using namespace std;
typedef long long ll;
typedef __int128 i128;
const int maxn = 100 + 5;
const i128 inf = 1e18 + 1;
string s;
ll n, k, w;
i128 scntf, cnt[maxn], cntf[maxn], dir[maxn], f[maxn][6], ans[6], l[6], r[6], nowans[6], p;
ll ab(ll x){ return x < 0 ? -x : x; }
void solve(int lvl, ll id, int v){
	if(!lvl){
		ans[v]++;
		return;
	}
	ll pre = 0, now = 0;
	for(int i = 1; i <= n; ++i){
		if(s[i] == 'F'){
			if(pre + cnt[lvl - 1] >= id){
				solve(lvl - 1, id - pre, (v + now) % 6);
				return;
			}
			for(int j = 0; j < 6; ++j) ans[(j + v + now) % 6] += f[lvl - 1][j];
			pre += cnt[lvl - 1], now = (now + dir[lvl - 1]) % 6;
		} else if(s[i] == 'L'){
			now = (now + 1) % 6;
			pre++;
			if(pre >= id) return;
		} else {
			now = (now + 5) % 6;
			pre++;
			if(pre >= id) return;
		}
	}
}
int main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	cin >> s >> k >> w;
	n = s.size();
	s = ' ' + s;
	for(int i = 1; i <= n; ++i) scntf += (s[i] == 'F');
	cnt[0] = cntf[0] = f[0][0] = 1;
	for(int i = 1; i <= k; ++i){
		cnt[i] = cnt[i - 1] + cntf[i - 1] * (n - 1);
		cntf[i] = cntf[i - 1] * scntf;
		cnt[i] = min(cnt[i], inf), cntf[i] = min(cntf[i], inf);
		int now = 0;
		for(int j = 1; j <= n; ++j){
			if(s[j] == 'F'){
				for(int l = 0; l < 6; ++l) f[i][(l + now) % 6] += f[i - 1][l];
				now = (now + dir[i - 1]) % 6;
			} else if(s[j] == 'L') now = (now + 1) % 6;
			else now = (now + 5) % 6;
		}
		for(int j = 0; j < 6; ++j) f[i][j] = min(f[i][j], inf);
		dir[i] = now;
	}
	solve(k, w, 0);
	swap(ans[1], ans[4]);
	for(int i = 0; i < 3; ++i) l[i] = -ans[i + 3], r[i] = ans[i], nowans[i] = ans[i] - ans[i + 3];
	sort(nowans, nowans + 3);
	p = nowans[1];
	for(int i = 0; i < 3; ++i) p = max(p, l[i]), p = min(p, r[i]);
	cout << ab(p - nowans[0]) + ab(p - nowans[1]) + ab(p - nowans[2]); 
	return 0;
}
```

---

### 题解 5：题解：AT_abc489_f [ABC489F] Koch Curve

- 作者：WuJiaNuo19（UID 1087233）
- 发布时间：2026-12-22 14:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3drtbxtb

[LINK](https://atcoder.jp/contests/abc489/tasks/abc489_f)

收获，对于这种将 $t_{i-1}$ 中的特定字符替换成 $s$ 的题目，

可以等价于将 $s$ 中的特定字符替换成 $T_{i-1}$。

证明一下，一个 $F$（本题特殊字符），共替换 $i$ 次。

替换一次得到 $s$。

对于 $s$ 中的 $L,R$，不需要再替换，剩下的 $F$ 都会再替换 $i-1$ 次，那么直接就是 $T_{i-1}$。

那么可以直接递推得到往每一个方向走的次数，然后按照中位数随机乱搞一下即可。

```
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=105;
string s;int k,w;
int len[N],rot[N],dir[N][6];//总共多少，旋转角度，向每个方向走了几步
void work(int *a){
	for(int i=0;i<6;++i)a[i]=min(a[i],w+1);
}
void calc(int t){
	if(t==0)return ;
	calc(t-1);int now=0;
	for(char c:s){
		if(c=='L')now=(now+1)%6,len[t]++;
		else if(c=='R')now=(now+5)%6,len[t]++;
		else{
			for(int i=0;i<6;++i){
				dir[t][(i+now)%6]+=dir[t-1][i];
			}
			work(dir[t]);
			now=(now+rot[t-1])%6;len[t]+=len[t-1];
			len[t]=min(len[t],w+1);
		}
	}
	rot[t]=now;
}
int f[N];

void solve(int t,int w,int r){
	if(!t)return f[r]++,void();
	for(char c:s){
		if(!w)break;
		if(c=='L')w--,r=(r+1)%6;
		else if(c=='R')w--,r=(r+5)%6;
		else{
			if(len[t-1]<=w){
				w-=len[t-1];
				for(int i=0;i<6;++i){
					f[(i+r)%6]+=dir[t-1][i];
				}
				work(f);
				r=(r+rot[t-1])%6;
			}
			else{
				solve(t-1,w,r);
				break;
			}
		}
	}
}
int c(int x){
	return abs(f[0]-f[3]-x)+abs(f[1]-f[4]+x)+abs(f[2]-f[5]-x);
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>s>>k>>w;
	len[0]=1,dir[0][0]=1;
	calc(k);solve(k,w,0);
	int l=-min({f[1],f[3],f[5]}),r=min({f[0],f[2],f[4]});
	vector<int>p;
	p.push_back(f[0]-f[3]);
	p.push_back(f[4]-f[1]);
	p.push_back(f[2]-f[5]);
	sort(p.begin(),p.end());
	if(p[1]<=r&&p[1]>=l)cout<<c(p[1]);
	else cout<<min(c(l),c(r));
	return 0;
}
```

---

