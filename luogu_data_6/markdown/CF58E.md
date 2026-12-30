# CF58E Expression

- 难度：省选/NOI−（difficulty=6）
- 标签：搜索, 剪枝
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF58E

## 题目描述

有一天，Vasya 在解算术题时，在本子上写下了一个表达式 $a+b=c$。等到老师检查作业时，发现 Vasya 算错了。现在 Vasya 想找借口。他说他只是忘了在数字 $a$、$b$ 和 $c$ 里写下一些数字，而且已经记不清原来的数字到底是什么了。请你帮 Vasya 找到这样的数 $x$、$y$ 和 $z$，满足以下条件：

- $x+y=z$；
- 在 $x+y=z$ 这个表达式中，可以删除若干位数字，使得结果变为 $a+b=c$；
- 表达式 $x+y=z$ 的长度最短。

## 输入格式

输入的唯一一行包含表达式 $a+b=c$（$1 \leq a,b,c \leq 10^6$，$a$、$b$ 和 $c$ 不含前导零），即 Vasya 写下的表达式。

## 输出格式

输出正确的表达式 $x+y=z$（$x$、$y$ 和 $z$ 是非负整数且不含前导零）。表达式 $x+y=z$ 中保留若干位数字后，能够变成 $a+b=c$。输出的表达式应尽量短。如果有多种答案，可以输出其中任意一种。

## 样例

### 样例输入 #1

```text
2+4=5
```

### 样例输出 #1

```text
21+4=25
```

### 样例输入 #2

```text
1+1=3
```

### 样例输出 #2

```text
1+31=32
```

### 样例输入 #3

```text
1+1=2
```

### 样例输出 #3

```text
1+1=2
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：Expression

- 作者：_ANIG_（UID 555287）
- 发布时间：2023-11-13 21:54
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/nji2hhlh

[传送门](https://www.luogu.com.cn/problem/CF58E)

设 $f_{a,b,c,d}$ 表示第一个数对上了后 $a$ 位，第二个数对上了后 $b$ 位，第三个数对上了后 $c$ 位，且进位为 $d$ 的最小操作次数。

直接三层循环枚举这一位填的值。

然后会发现无法处理前导零，那就再加 $3$ 维 $0/1$，表示每个数当前是否在填前导零。

输出方案直接记录路径即可。

$9$ 层循环，喜提最劣解。
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
string s;
int a,b,c,f[2][2][2][55][55][55][2],n,pw[55],r1,r2,r3,ans1,ans2,ans3,ops;
struct node{
    int n1,n2,n3,a,b,c,d;
}lst[2][2][2][55][55][55][2];
void solve(int t1,int t2,int t3,int aq,int bq,int cq,int d){
    if(aq==0&&bq==0&&cq==0)return;
    node cc=lst[t1][t2][t3][aq][bq][cq][d];
    int k1=cc.a==10,k2=cc.b==10,k3=cc.c==10;
    if(cc.a==10)cc.a=a/pw[aq-1]%10;
    if(cc.b==10)cc.b=b/pw[bq-1]%10;
    if(cc.c==10)cc.c=c/pw[cq-1]%10;
    ans1=ans1*10+cc.a,ans2=ans2*10+cc.b,ans3=ans3*10+cc.c;
    solve(cc.n1,cc.n2,cc.n3,aq-k1,bq-k2,cq-k3,cc.d);
}
signed main(){
    cin>>s;
    int nw=0;
    for(int i=0;i<s.size();i++){
        if(s[i]=='+'){
            a=nw;
            nw=0;
        }else if(s[i]=='='){
            b=nw;
            nw=0;
        }else{
            nw=nw*10+s[i]-'0';
        }
    }
    if(a<b)ops=1,swap(a,b);
    pw[0]=1;
    n=18;
    for(int i=1;i<=n;i++)pw[i]=pw[i-1]*10;
    c=nw;
    memset(f,0x3f,sizeof(f));
    f[0][0][0][0][0][0][0]=0;
    for(int i=0;i<=n;i++){
        for(int j=0;j<=n;j++){
            for(int k=0;k<=n;k++){
                if(i==0&&j==0&&k==0)continue;
                for(int t1=0;t1<=1;t1++)for(int t2=0;t2<=1;t2++)for(int t3=0;t3<=1;t3++){
                int ans0=1e9,ans1=1e9;
                for(int i1=0;i1<=10;i1++){
                    for(int i2=0;i2<=10;i2++){
                        for(int i3=0;i3<=10;i3++){
                            int nd=3,aa=i1,bb=i2,cc=i3,n1=t1,n2=t2,n3=t3;
                            if(i==0&&i1==10)continue;
                            if(j==0&&i2==10)continue;
                            if(k==0&&i3==10)continue;
                            if(i1==10&&pw[i-1]>a&&!t1)nd++;
                            if(i2==10&&pw[j-1]>b&&!t2)nd++;
                            if(i3==10&&pw[k-1]>c&&!t3)nd++;
                            if(i1==10)aa=a/pw[i-1]%10,nd--;
                            if(i2==10)bb=b/pw[j-1]%10,nd--;
                            if(i3==10)cc=c/pw[k-1]%10,nd--;
                            if(aa)n1=0;
                            if(bb)n2=0;
                            if(cc)n3=0;
                            if((aa+bb)%10==cc){
                                if(aa+bb>=10){
                                    if(f[n1][n2][n3][i-(i1==10)][j-(i2==10)][k-(i3==10)][0]+nd<ans1)ans1=f[n1][n2][n3][i-(i1==10)][j-(i2==10)][k-(i3==10)][0]+nd,lst[t1][t2][t3][i][j][k][1]=(node){n1,n2,n3,i1,i2,i3,0};
                                }else{
                                    if(f[n1][n2][n3][i-(i1==10)][j-(i2==10)][k-(i3==10)][0]+nd<ans0)ans0=f[n1][n2][n3][i-(i1==10)][j-(i2==10)][k-(i3==10)][0]+nd,lst[t1][t2][t3][i][j][k][0]=(node){n1,n2,n3,i1,i2,i3,0};
                                }
                            }else if((aa+bb+1)%10==cc){
                                if(aa+bb+1>=10){
                                    if(f[n1][n2][n3][i-(i1==10)][j-(i2==10)][k-(i3==10)][1]+nd<ans1)ans1=f[n1][n2][n3][i-(i1==10)][j-(i2==10)][k-(i3==10)][1]+nd,lst[t1][t2][t3][i][j][k][1]=(node){n1,n2,n3,i1,i2,i3,1};
                                }else{
                                    if(f[n1][n2][n3][i-(i1==10)][j-(i2==10)][k-(i3==10)][1]+nd<ans0)ans0=f[n1][n2][n3][i-(i1==10)][j-(i2==10)][k-(i3==10)][1]+nd,lst[t1][t2][t3][i][j][k][0]=(node){n1,n2,n3,i1,i2,i3,1};
                                }
                            }
                        }
                    }
                }
                f[t1][t2][t3][i][j][k][0]=ans0,f[t1][t2][t3][i][j][k][1]=ans1;
                }
            }
        }
    }
    int as=log(a)+1,bs=log(b)+1,cs=log(c)+1;
    r1=as,r2=bs,r3=cs;
    for(int i=as;i<=n;i++){
        for(int j=bs;j<=n;j++){
            for(int k=cs;k<=n;k++){
                if(f[1][1][1][i][j][k][0]<f[1][1][1][r1][r2][r3][0])r1=i,r2=j,r3=k;
            }
        }
    }
    solve(1,1,1,r1,r2,r3,0);
  if(ops)swap(ans1,ans2);
    cout<<ans1<<"+"<<ans2<<"="<<ans3;
}
```

---

### 题解 2：CF58E Expression 题解

- 作者：Copyright_C（UID 498837）
- 发布时间：2025-01-16 21:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fp9ki651

## [[CF58E] Expression](https://www.luogu.com.cn/problem/CF58E)

上面的题解说的都不怎么详细。虽然是道搜索题，但是不能胡搜，搜的思路还是值得学习的。

首先需要明确，为了使最终的答案尽可能短，我们应该**尽可能少地**创造新的数位，所以盲目枚举左右两边加什么数是不可取的，我们应该**从低位向高位依次判断**。

搜到当前位时，分为两种情况：当前位满足要求、当前位不满足要求。若当前位满足要求，我们就不需要再考虑当前位了，开始考虑高位，所以我们给当前循环的 $a,b,c$ 全部 $\div10$；若当前位不满足要求，我们再一一枚举 $a,b,c$，给 $a,b,c$ 的最后一位加上一个数字然后继续搜。同样是因为我们应该尽可能少地创造新的数位，所以一旦我们给一个数的最后一位加上一个数字 $i$（即 $a\gets a\times10+i$，$b,c$ 同理），这个 $i$ 直接就是 $c$ 和 $b$ 的个位的差值。同理，如果是 $b$ 就是 $c$ 和 $a$ 的个位的差值，$c$ 就是 $a$ 与 $b$ 的个位的和。别忘了考虑进位。

需要特判的是当 $c=0$ 时，这时我们只需要将 $c$ 的最高位处理成 $a+b+\text{进位}$ 即可。

代码和 $\textsf{MilkyCoffee}$ 的差不多，就不贴了。

---

### 题解 3：题解：CF58E Expression

- 作者：l56983（UID 752628）
- 发布时间：2025-08-19 14:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6ruzndl4

@[MilkyCoffee](https://www.luogu.com.cn/user/317198)  
感谢大佬的思路，但是大佬被 hack 了，这里补一篇能过 hack 数据的。

首先观察 hack 数据，观察该数据为什么能 hack 三篇题解。  
经调试发现，本来是补了 $6$ 位数的答案，可程序记录下来却算作只补了 $4$ 位数！而正确的答案却因为补了 $5$ 位数以至于被最优性剪枝减掉而错失了作为正确答案的机会。  
而调试又发现，出现这种错误的原因是在数前添加 $0$ 时不算做一个数。  
举个例子：  
从 $812$ 到 $90812$  
我们添加了两个数，但是程序却只算作了一个数。  
而原因就出在这里。  
```cpp
if((a+b+jw)%10==c%10)
{
  dfs(a/10,b/10,c/10,(a%10+b%10+jw)/10,na+(a%10)*p[deep],nb+(b%10)*p[deep],nc+(c%10)*p[deep],now,deep+1);
}

```
假如 $a$ 或 $b$ 或 $c$ 是 $0$ 怎么办？  
很明显这里会少算在前面加的 $0$！  
那很简单了！既然已经知道少算了 $0$，补上不就行了。  
于是再往搜索里多传三个参数同来表示少补的 $0$，如果要往后加数，就让答案把欠的 $0$ 都补上！  
我们枚举情况如下：  
第一种为 $a$ 为 0，$b$ 不为 $0$。此时只有 $a$ 欠了一个 $0$。  
第二种为 $b$ 为 $0$，$a$ 不为 $0$。此时只有 $b$ 欠了一个 $0$。  
第三种为 $c$ 为 $0$，此时 $a$ 和 $b$ 肯定为 $0$，所以三个数都欠了一个 $0$。  
第四种，都不是 $0$，谁也不欠。  
于是，我们得到了如下代码。  
```cpp
	if((a+b+jw)%10==c%10)
	{
		if(a==0&&b&&c)//只有a是0 
		{
			dfs(a/10,b/10,c/10,(a%10+b%10+jw)/10,na+(a%10)*p[deep],nb+(b%10)*p[deep],nc+(c%10)*p[deep],now,deep+1,tmpa+1,tmpb,tmpc);
		}
		else if(b==0&&a&&c)//只有b是0 
		{
			dfs(a/10,b/10,c/10,(a%10+b%10+jw)/10,na+(a%10)*p[deep],nb+(b%10)*p[deep],nc+(c%10)*p[deep],now,deep+1,tmpa,tmpb+1,tmpc);
		}
		else if(c==0)//a,b,c都是0 
		{
			dfs(a/10,b/10,c/10,(a%10+b%10+jw)/10,na+(a%10)*p[deep],nb+(b%10)*p[deep],nc+(c%10)*p[deep],now,deep+1,tmpa+1,tmpb+1,tmpc+1);
		}
		else//都不是0 
		{
			dfs(a/10,b/10,c/10,(a%10+b%10+jw)/10,na+(a%10)*p[deep],nb+(b%10)*p[deep],nc+(c%10)*p[deep],now,deep+1,tmpa,tmpb,tmpc);
		}
		return;
	}	
	dfs(a*10+(c%10-b%10-jw+10)%10,b,c,jw,na,nb,nc,now+1+tmpa,deep,0,tmpb,tmpc);//加上a的0 
	dfs(a,b*10+(c%10-a%10-jw+10)%10,c,jw,na,nb,nc,now+1+tmpb,deep,tmpa,0,tmpc);//加上b的0 
	dfs(a,b,c*10+(a%10+b%10+jw)%10,jw,na,nb,nc,now+1+tmpc,deep,tmpa,tmpb,0);//加上c的0 
```
至此，我们便不再被 hack 了！  
完整代码展示：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int inf=INT_MAX;
string s;
int num[4];
int w[4];
int fl=1;
int asa,asb,asc;
int p[20]={1};
int ans=inf;
void dfs(int a,int b,int c,int jw,int na,int nb,int nc,int now,int deep,int tmpa,int tmpb,int tmpc)
{
	if(now>=ans) return;
	if(a==0&&b==0&&c==0&&jw==0)
	{
		ans=now,asa=na,asb=nb,asc=nc;
		return;
	}
	if(c==0)
	{
		int res=a+b+jw;
		int tmp=0;
		while(res!=0)
		{
			tmp++;
			res/=10;
		}
		dfs(0,0,0,0,na+p[deep]*a,nb+p[deep]*b,nc+p[deep]*(a+b+jw),now+tmp,deep+1,tmpa,tmpb,tmpc);
		return;
	}
	if((a+b+jw)%10==c%10)
	{
		if(a==0&&b&&c)//只有a是0 
		{
			dfs(a/10,b/10,c/10,(a%10+b%10+jw)/10,na+(a%10)*p[deep],nb+(b%10)*p[deep],nc+(c%10)*p[deep],now,deep+1,tmpa+1,tmpb,tmpc);
		}
		else if(b==0&&a&&c)//只有b是0 
		{
			dfs(a/10,b/10,c/10,(a%10+b%10+jw)/10,na+(a%10)*p[deep],nb+(b%10)*p[deep],nc+(c%10)*p[deep],now,deep+1,tmpa,tmpb+1,tmpc);
		}
		else if(c==0)//a,b,c都是0 
		{
			dfs(a/10,b/10,c/10,(a%10+b%10+jw)/10,na+(a%10)*p[deep],nb+(b%10)*p[deep],nc+(c%10)*p[deep],now,deep+1,tmpa+1,tmpb+1,tmpc+1);
		}
		else//都不是0 
		{
			dfs(a/10,b/10,c/10,(a%10+b%10+jw)/10,na+(a%10)*p[deep],nb+(b%10)*p[deep],nc+(c%10)*p[deep],now,deep+1,tmpa,tmpb,tmpc);
		}
		return;
	}	
	dfs(a*10+(c%10-b%10-jw+10)%10,b,c,jw,na,nb,nc,now+1+tmpa,deep,0,tmpb,tmpc);//加上a的0 
	dfs(a,b*10+(c%10-a%10-jw+10)%10,c,jw,na,nb,nc,now+1+tmpb,deep,tmpa,0,tmpc);//加上b的0 
	dfs(a,b,c*10+(a%10+b%10+jw)%10,jw,na,nb,nc,now+1+tmpc,deep,tmpa,tmpb,0);//加上c的0 
}
signed main()
{
	cin>>s;
	for(int i=0;i<s.length();i++)
	{
		if(s[i]>='0'&&s[i]<='9')
		{
			num[fl]*=10;
			w[fl]++;
			num[fl]+=s[i]-'0';
		}
		else
		{
			fl+=1;
		}
	}
	if(num[1]+num[2]==num[3])
	{
		cout<<s;
		return 0;
	}
	for(int i=1;i<=18;i++)
	{
		p[i]=p[i-1]*10;
	}
	dfs(num[1],num[2],num[3],0,0,0,0,0,0,0,0,0);
	cout<<asa<<"+"<<asb<<"="<<asc;
	return 0;
}

```

---

